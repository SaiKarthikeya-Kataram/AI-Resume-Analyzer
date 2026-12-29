
from flask import Flask, render_template, request
from markupsafe import escape
import logging


app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

app.logger.setLevel(logging.INFO)


# Dashboard Data

def get_dashboard():

    return {
        "app_name": "ResumeAI",
        "page_title": "Analyze your resume",
        "description": "Discover your strengths and plan your next career move.",
        "status": "Awaiting analysis",
        "analyzed": False,
        "score": None,

        "statistics": [
            {
                "title": "Total Analyses",
                "value": "0",
                "icon": "file",
                "description": "No analyses completed"
            },
            {
                "title": "Latest Match",
                "value": "--",
                "icon": "target",
                "description": "Awaiting your first analysis"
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


# Sample Analysis Results

def get_sample_results(role, resume_text, filename):

    return {
        "role": role,
        "score": 85,
        "resume_characters": len(resume_text),
        "filename": filename,
        "is_demo": True,

        "skills": [
            "Python",
            "Git",
            "GitHub",
            "Flask",
            "HTML",
            "CSS"
        ],

        "missing_skills": [
            "Machine Learning",
            "SQL",
            "PyTorch",
            "LLMs"
        ],

        "suggestions": [
            "Add measurable achievements where supported by your experience.",
            "Highlight relevant technical skills.",
            "Improve project descriptions.",
            "Include links to relevant GitHub repositories.",
            "Use clear and consistent resume formatting."
        ],

        "roadmap": [
            {
                "title": "Python and SQL",
                "duration": "Weeks 1-2",
                "description": "Strengthen programming and database fundamentals."
            },
            {
                "title": "Machine Learning",
                "duration": "Weeks 3-5",
                "description": "Learn algorithms, preprocessing and model evaluation."
            },
            {
                "title": "Deep Learning",
                "duration": "Weeks 6-8",
                "description": "Understand neural networks and build practical projects."
            },
            {
                "title": "LLMs and AI Applications",
                "duration": "Weeks 9-12",
                "description": "Build applications using language models and APIs."
            }
        ],

        "projects": [
            {
                "title": "AI Text Detector",
                "level": "Intermediate",
                "description": "Build a model that classifies human-written and AI-generated text."
            },
            {
                "title": "Customer Churn Prediction",
                "level": "Beginner",
                "description": "Train a machine learning model to predict customer churn."
            },
            {
                "title": "Document Question Answering",
                "level": "Advanced",
                "description": "Build an application that answers questions from documents."
            }
        ],

        "interview_questions": [
            "What is supervised learning?",
            "Explain overfitting and underfitting.",
            "What is the difference between training and testing data?",
            "How does a transformer model work?",
            "Explain one of your projects and the challenges you faced."
        ]
    }


# Homepage

@app.route("/")
def home():

    return render_template(
        "index.html",
        dashboard=get_dashboard()
    )


# Login Page

@app.route("/login")
def login():

    return render_template("login.html")


# Registration Page

@app.route("/register")
def register():

    return render_template("register.html")


# Reusable Validation Error Function

def validation_error(message, role, resume_text, consent):

    return render_template(
        "index.html",
        dashboard=get_dashboard(),
        error=message,
        role=role,
        resume_text=resume_text,
        consent=consent
    ), 400


# Resume Analysis

@app.route("/analyze", methods=["GET", "POST"])
def analyze():

    if request.method == "POST":

        role = request.form.get("role", "").strip()

        resume_text = request.form.get(
            "resume_text", ""
        ).strip()

        resume_file = request.files.get("resume")

        consent = request.form.get("consent") == "on"

        has_file = bool(
            resume_file and resume_file.filename
        )


        # Validate Target Job Role

        if not role:

            app.logger.warning("Missing target job role")

            return validation_error(
                "Please enter your target job role.",
                role,
                resume_text,
                consent
            )


        # Validate Consent

        if not consent:

            app.logger.warning("User consent missing")

            return validation_error(
                "Please provide your consent.",
                role,
                resume_text,
                consent
            )


        # Validate Resume Input

        if not resume_text and not has_file:

            app.logger.warning("Resume input missing")

            return validation_error(
                "Please upload or paste your resume.",
                role,
                resume_text,
                consent
            )


        # Prevent Duplicate Input

        if resume_text and has_file:

            app.logger.warning("Duplicate resume input")

            return validation_error(
                "Please choose only one resume input method.",
                role,
                resume_text,
                consent
            )


        # Validate File Extension

        if has_file:

            filename = resume_file.filename

            if not filename.lower().endswith(
                (".pdf", ".docx")
            ):

                app.logger.warning(
                    "Unsupported file extension"
                )

                return validation_error(
                    "Only PDF and DOCX files are allowed.",
                    role,
                    resume_text,
                    consent
                )

        else:

            filename = "No file uploaded"


        # Successful Validation

        app.logger.info("Resume validation successful")


        # Generate Sample Results

        results = get_sample_results(
            role,
            resume_text,
            filename
        )


        # Display Results Page

        return render_template(
            "results.html",
            results=results
        )

    return "GET request received successfully!"


# Dynamic User Route

@app.route("/user/<name>")
def user(name):

    return f"Welcome, {escape(name)}!"


# Dynamic Analysis History Route

@app.route("/history/<int:analysis_id>")
def view_analysis(analysis_id):

    return f"Viewing Resume Analysis ID: {analysis_id}"


# Overview Page

@app.route("/overview")
def overview():

    return render_template("overview.html")


# Skill Gaps Page

@app.route("/skill-gaps")
def skill_gaps():

    return render_template(
        "feature_page.html",
        title="Skill Gaps",
        description="Analyze your resume to discover missing skills."
    )


# Career Roadmap Page

@app.route("/career-roadmap")
def career_roadmap():

    return render_template(
        "feature_page.html",
        title="Career Roadmap",
        description="Your personalized career roadmap will appear here."
    )


# Interview Preparation Page

@app.route("/interview-prep")
def interview_prep():

    return render_template(
        "feature_page.html",
        title="Interview Prep",
        description="Your interview questions will appear here."
    )


# Analysis History Page

@app.route("/history")
def history():

    return render_template(
        "feature_page.html",
        title="Analysis History",
        description="No previous analyses available."
    )


# Settings Page

@app.route("/settings")
def settings():

    return render_template(
        "feature_page.html",
        title="Settings",
        description="Account settings will be available after authentication."
    )


# 404 - Page Not Found

@app.errorhandler(404)
def page_not_found(error):

    return "Error: Page not found.", 404


# 405 - Method Not Allowed

@app.errorhandler(405)
def method_not_allowed(error):

    return "Error: HTTP method not allowed.", 405


# 413 - Request Too Large

@app.errorhandler(413)
def request_too_large(error):

    app.logger.warning("Request size limit exceeded")

    return render_template(
        "index.html",
        dashboard=get_dashboard(),
        error="Request size must not exceed 5 MB."
    ), 413


# 500 - Internal Server Error

@app.errorhandler(500)
def internal_server_error(error):

    return "Error: Something went wrong. Please try again later.", 500


# Run Flask Application

if __name__ == "__main__":

    app.run(debug=True)
