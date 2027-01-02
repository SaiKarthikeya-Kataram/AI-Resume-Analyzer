import os
import re
import logging

from datetime import timedelta
from functools import wraps
from pathlib import Path

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    g,
    abort
)

from markupsafe import escape

from flask_wtf.csrf import CSRFProtect, CSRFError

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from database import db, get_database_url, get_connect_args

from models import User

from security import limiter, add_security_headers

from resume_parser import (
    ResumeParserError,
    process_uploaded_resume,
    process_pasted_resume,
    MAX_FILE_SIZE,
    MAX_RESUME_CHARACTERS
)

from complete_analysis import analyze_resume_completely
from ai_service import AIServiceError
from resume_privacy import PrivacyError


# ==========================================
# APPLICATION CONFIGURATION
# ==========================================

app = Flask(__name__)

TESTING_MODE = os.getenv("RESUMEAI_TESTING") == "1"

if TESTING_MODE:

    app.config["TESTING"] = True

    app.config["SECRET_KEY"] = (
        "resumeai-testing-key-not-for-production"
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "sqlite:///:memory:"
    )

    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {}

else:

    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]

    app.config["SQLALCHEMY_DATABASE_URI"] = (
        get_database_url()
    )

    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
        "connect_args": get_connect_args(),
        "pool_pre_ping": True,
        "pool_recycle": 300
    }


app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

app.config["SESSION_COOKIE_NAME"] = "resumeai_session"

app.config["SESSION_COOKIE_HTTPONLY"] = True

app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.config["SESSION_COOKIE_SECURE"] = False

app.config["PERMANENT_SESSION_LIFETIME"] = (
    timedelta(minutes=30)
)

app.config["SESSION_REFRESH_EACH_REQUEST"] = True

MAX_ROLE_LENGTH = 100


# ==========================================
# EXTENSIONS
# ==========================================

db.init_app(app)

csrf = CSRFProtect(app)

limiter.init_app(app)

app.after_request(add_security_headers)

app.logger.setLevel(logging.INFO)


# ==========================================
# AUTHENTICATED USER
# ==========================================

@app.before_request
def load_logged_in_user():

    g.user = None

    user_id = session.get("user_id")

    if user_id is None:
        return

    try:

        g.user = db.session.get(User, user_id)

    except SQLAlchemyError:

        db.session.rollback()

        app.logger.error(
            "Unable to load authenticated user"
        )

        abort(503)

    if g.user is None:

        session.clear()


# ==========================================
# LOGIN REQUIRED DECORATOR
# ==========================================

def login_required(view_function):

    @wraps(view_function)
    def wrapped_view(*args, **kwargs):

        if g.user is None:

            flash(
                "Please sign in to continue.",
                "error"
            )

            return redirect(url_for("login"))

        return view_function(*args, **kwargs)

    return wrapped_view


# ==========================================
# DASHBOARD DATA
# ==========================================

def get_dashboard():

    return {
        "app_name": "ResumeAI",

        "page_title": "Analyze your resume",

        "description": (
            "Discover your strengths and plan "
            "your next career move."
        ),

        "status": "Awaiting analysis",

        "analyzed": False,

        "score": None,

        "statistics": [
            {
                "title": "Total Analyses",
                "value": "0",
                "icon": "file",
                "description": "No AI analyses completed"
            },
            {
                "title": "Latest Match",
                "value": "--",
                "icon": "target",
                "description": "Awaiting AI analysis"
            },
            {
                "title": "Skills Identified",
                "value": "--",
                "icon": "chart",
                "description": "Upload your resume to begin"
            }
        ],

        "insights": [
            {
                "title": "Skill Match",
                "description": "Not analyzed yet",
                "icon": "target"
            },
            {
                "title": "Missing Skills",
                "description": "Not analyzed yet",
                "icon": "chart"
            },
            {
                "title": "Career Roadmap",
                "description": "Not generated yet",
                "icon": "roadmap"
            }
        ]
    }


# ==========================================
# RESUME PROCESSING RESULTS
# ==========================================

def get_processing_results(
    role,
    resume_text,
    filename,
    source
):

    return {
        "role": role,
        "filename": filename,
        "source": source,

        "resume_characters": len(resume_text),

        "word_count": len(
            resume_text.split()
        ),

        "line_count": sum(
            1
            for line in resume_text.splitlines()
            if line.strip()
        ),

        "processing_successful": True,
        "ai_analyzed": False
    }


# ==========================================
# HOME ROUTE
# ==========================================

@app.route("/")
@login_required
def home():

    return render_template(
        "index.html",
        dashboard=get_dashboard()
    )


# ==========================================
# LOGIN ROUTE
# ==========================================

@app.route("/login", methods=["GET", "POST"])
@limiter.limit("5 per minute", methods=["POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        if not email or not password:

            return render_template(
                "login.html",
                error="Please enter your email and password.",
                email=email
            ), 400

        if len(email) > 255 or len(password) > 128:

            return render_template(
                "login.html",
                error="Invalid email or password.",
                email=email
            ), 400

        try:

            user = db.session.execute(
                select(User).where(User.email == email)
            ).scalar_one_or_none()

            if user is None or not user.check_password(
                password
            ):

                app.logger.warning(
                    "Invalid login attempt"
                )

                return render_template(
                    "login.html",
                    error="Invalid email or password.",
                    email=email
                ), 401

            session.clear()

            session.permanent = True

            session["user_id"] = user.id

            app.logger.info(
                "User logged in successfully"
            )

            return redirect(url_for("home"))

        except SQLAlchemyError:

            db.session.rollback()

            app.logger.error(
                "Database error during login"
            )

            return render_template(
                "login.html",
                error="Login is temporarily unavailable.",
                email=email
            ), 503

    return render_template("login.html")


# ==========================================
# LOGOUT ROUTE
# ==========================================

@app.route("/logout", methods=["POST"])
def logout():

    session.clear()

    app.logger.info(
        "User logged out successfully"
    )

    flash(
        "You have been logged out successfully.",
        "success"
    )

    return redirect(url_for("login"))


# ==========================================
# REGISTRATION ROUTE
# ==========================================

@app.route("/register", methods=["GET", "POST"])
@limiter.limit("3 per minute", methods=["POST"])
def register():

    if request.method == "POST":

        name = request.form.get(
            "name", ""
        ).strip()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        confirm_password = request.form.get(
            "confirm_password", ""
        )

        def registration_error(message):

            return render_template(
                "register.html",
                error=message,
                name=name,
                email=email
            ), 400

        if not all([
            name,
            email,
            password,
            confirm_password
        ]):

            return registration_error(
                "Please complete all fields."
            )

        if len(name) > 100:

            return registration_error(
                "Name must not exceed 100 characters."
            )

        if (
            len(email) > 255
            or not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email
            )
        ):

            return registration_error(
                "Please enter a valid email address."
            )

        if len(password) < 8:

            return registration_error(
                "Password must contain at least 8 characters."
            )

        if len(password) > 128:

            return registration_error(
                "Password must not exceed 128 characters."
            )

        if password != confirm_password:

            return registration_error(
                "Passwords do not match."
            )

        try:

            existing_user = db.session.execute(
                select(User).where(User.email == email)
            ).scalar_one_or_none()

            if existing_user:

                return registration_error(
                    "An account with this email already exists."
                )

            new_user = User(
                name=name,
                email=email
            )

            new_user.set_password(password)

            db.session.add(new_user)

            db.session.commit()

        except IntegrityError:

            db.session.rollback()

            return registration_error(
                "Unable to create account. "
                "The email may already be registered."
            )

        except SQLAlchemyError:

            db.session.rollback()

            app.logger.error(
                "Database error during registration"
            )

            return render_template(
                "register.html",
                error="Registration is temporarily unavailable.",
                name=name,
                email=email
            ), 503

        app.logger.info(
            "New user registered successfully"
        )

        flash(
            "Account created successfully! Please sign in.",
            "success"
        )

        return redirect(url_for("login"))

    return render_template("register.html")


# ==========================================
# VALIDATION ERROR RESPONSE
# ==========================================

def validation_error(
    message,
    role,
    resume_text,
    consent,
    status_code=400
):

    return render_template(
        "index.html",
        dashboard=get_dashboard(),
        error=message,
        role=role,
        resume_text=resume_text,
        consent=consent
    ), status_code


# ==========================================
# ADVANCED RESUME ANALYSIS ROUTE
# ==========================================

@app.route("/analyze", methods=["GET", "POST"])
@login_required
@limiter.limit(
    "10 per minute",
    methods=["POST"],
    key_func=lambda: (
        str(g.user.id)
        if g.user is not None
        else request.remote_addr
    )
)
def analyze():

    if request.method == "POST":

        # ==================================
        # 1. RECEIVE FORM DATA
        # ==================================

        role = request.form.get(
            "role", ""
        ).strip()

        resume_text = request.form.get(
            "resume_text", ""
        )

        resume_file = request.files.get(
            "resume"
        )

        consent = (
            request.form.get("consent") == "on"
        )

        has_file = bool(
            resume_file and resume_file.filename
        )

        has_text = bool(
            resume_text.strip()
        )

        # ==================================
        # 2. VALIDATE FORM DATA
        # ==================================

        if not role:

            return validation_error(
                "Please enter your target job role.",
                role,
                "",
                consent
            )

        if len(role) > MAX_ROLE_LENGTH:

            return validation_error(
                "Target job role must not exceed "
                "100 characters.",
                "",
                "",
                consent
            )

        if not consent:

            return validation_error(
                "Please provide your consent.",
                role,
                "",
                consent
            )

        if not has_text and not has_file:

            return validation_error(
                "Please upload or paste your resume.",
                role,
                "",
                consent
            )

        if has_text and has_file:

            return validation_error(
                "Please choose only one resume "
                "input method.",
                role,
                "",
                consent
            )

        try:

            # ==================================
            # 3. PROCESS RESUME DOCUMENT
            # ==================================

            if has_file:

                original_filename = (
                    resume_file.filename
                )

                try:

                    file_data = resume_file.read(
                        MAX_FILE_SIZE + 1
                    )

                finally:

                    resume_file.close()

                processed_text = (
                    process_uploaded_resume(
                        original_filename,
                        file_data
                    )
                )

                filename = Path(
                    original_filename.replace(
                        "\\", "/"
                    )
                ).name

                source = (
                    "PDF document"
                    if filename.lower().endswith(".pdf")
                    else "DOCX document"
                )

            else:

                processed_text = (
                    process_pasted_resume(
                        resume_text
                    )
                )

                filename = "No file uploaded"
                source = "Pasted text"

            # ==================================
            # 4. DOCUMENT PROCESSING STATISTICS
            # ==================================

            results = get_processing_results(
                role,
                processed_text,
                filename,
                source
            )

            app.logger.info(
                "Resume processing completed."
            )

            # ==================================
            # 5. COMPLETE ADVANCED AI ANALYSIS
            # ==================================

            app.logger.info(
                "Complete local AI analysis started."
            )

            ai_result = analyze_resume_completely(
                resume_text=processed_text,
                target_role=role,
                consent=consent
            )

            # ==================================
            # 6. PREPARE WEBSITE RESULTS
            # ==================================

            results["ai_analyzed"] = True

            # Existing dashboard compatibility.

            results["analysis"] = (
                ai_result["analysis"]
            )

            # Complete advanced analysis.

            results["advanced_analysis"] = (
                ai_result["advanced_analysis"]
            )

            # AI performance and privacy metadata.

            results["metadata"] = (
                ai_result["metadata"]
            )

            app.logger.info(
                "Local AI analysis completed."
            )

            # ==================================
            # 7. RENDER RESULTS DASHBOARD
            # ==================================

            return render_template(
                "results.html",
                results=results
            )

        # ==================================
        # 8. DOCUMENT PROCESSING ERRORS
        # ==================================

        except ResumeParserError as error:

            app.logger.warning(
                "Resume processing rejected: %s",
                error.code
            )

            status_code = (
                413
                if error.code == "FILE_TOO_LARGE"
                else 400
            )

            return validation_error(
                str(error),
                role,
                "",
                consent,
                status_code
            )

        # ==================================
        # 9. PRIVACY AND CONSENT ERRORS
        # ==================================

        except PrivacyError as error:

            app.logger.warning(
                "Privacy validation rejected: %s",
                error.code
            )

            return validation_error(
                str(error),
                "",
                "",
                False,
                error.status_code
            )

        # ==================================
        # 10. AI SERVICE ERRORS
        # ==================================

        except AIServiceError as error:

            app.logger.warning(
                "AI analysis failed: %s",
                error.code
            )

            return validation_error(
                str(error),
                role,
                "",
                False,
                error.status_code
            )

    return "GET request received successfully!"


# ==========================================
# EXISTING PRACTICE ROUTES
# ==========================================

@app.route("/user/<name>")
@login_required
def user(name):

    return f"Welcome, {escape(name)}!"


@app.route("/history/<int:analysis_id>")
@login_required
def view_analysis(analysis_id):

    return f"Viewing Resume Analysis ID: {analysis_id}"


# ==========================================
# DASHBOARD ROUTES
# ==========================================

@app.route("/overview")
@login_required
def overview():

    return render_template("overview.html")


@app.route("/skill-gaps")
@login_required
def skill_gaps():

    return render_template(
        "feature_page.html",
        title="Skill Gaps",
        description=(
            "Analyze your resume to discover missing skills."
        )
    )


@app.route("/career-roadmap")
@login_required
def career_roadmap():

    return render_template(
        "feature_page.html",
        title="Career Roadmap",
        description=(
            "Your personalized career roadmap will appear here."
        )
    )


@app.route("/interview-prep")
@login_required
def interview_prep():

    return render_template(
        "feature_page.html",
        title="Interview Prep",
        description=(
            "Your interview questions will appear here."
        )
    )


@app.route("/history")
@login_required
def history():

    return render_template(
        "feature_page.html",
        title="Analysis History",
        description="No previous analyses available."
    )


@app.route("/settings")
@login_required
def settings():

    return render_template(
        "feature_page.html",
        title="Settings",
        description=(
            "Account settings will be available "
            "after authentication."
        )
    )


# ==========================================
# SECURITY ERROR HANDLERS
# ==========================================

@app.errorhandler(CSRFError)
def handle_csrf_error(error):

    app.logger.warning(
        "CSRF validation failed"
    )

    return render_template(
        "security_error.html",
        error_code=400,
        error_title="Invalid Security Token",
        error_message=(
            "Your form could not be verified. "
            "Please return to the page and try again."
        )
    ), 400


@app.errorhandler(429)
def rate_limit_exceeded(error):

    app.logger.warning(
        "Rate limit exceeded"
    )

    response = error.get_response()

    response.set_data(
        render_template(
            "security_error.html",
            error_code=429,
            error_title="Too Many Requests",
            error_message=(
                "You have made too many requests. "
                "Please wait before trying again."
            )
        )
    )

    response.content_type = "text/html; charset=utf-8"

    return response


# ==========================================
# APPLICATION ERROR HANDLERS
# ==========================================

@app.errorhandler(404)
def page_not_found(error):

    return "Error: Page not found.", 404


@app.errorhandler(405)
def method_not_allowed(error):

    response = error.get_response()

    response.set_data(
        "Error: HTTP method not allowed."
    )

    return response


@app.errorhandler(413)
def request_too_large(error):

    app.logger.warning(
        "Request size limit exceeded"
    )

    if getattr(g, "user", None) is None:

        return render_template(
            "security_error.html",
            error_code=413,
            error_title="Request Too Large",
            error_message=(
                "Request size must not exceed 5 MB."
            )
        ), 413

    return render_template(
        "index.html",
        dashboard=get_dashboard(),
        error="Request size must not exceed 5 MB."
    ), 413


@app.errorhandler(500)
def internal_server_error(error):

    return (
        "Error: Something went wrong. "
        "Please try again later."
    ), 500


# ==========================================
# START APPLICATION
# ==========================================

if __name__ == "__main__":

    if TESTING_MODE:

        raise SystemExit(
            "Testing mode is enabled. "
            "Remove RESUMEAI_TESTING before starting the server."
        )

    app.run(debug=True)