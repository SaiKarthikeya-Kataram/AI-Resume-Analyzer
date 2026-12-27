from flask import Flask, render_template, request
from markupsafe import escape
import logging

app = Flask(__name__)

# Application configuration
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

# Configure logging
app.logger.setLevel(logging.INFO)


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Login page
@app.route("/login")
def login():
    return "Login Page"


# Resume analysis
@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    if request.method == "POST":

        # Receive form data
        role = request.form.get("role", "").strip()
        resume_text = request.form.get("resume_text", "").strip()
        resume_file = request.files.get("resume")
        consent = request.form.get("consent") == "on"

        has_file = bool(resume_file and resume_file.filename)

        # 1. Validate target job role
        if not role:
            app.logger.warning("Missing target job role")
            return "Error: Please enter your target job role.", 400

        # 2. Validate user consent
        if not consent:
            app.logger.warning("User consent missing")
            return "Error: Please provide your consent.", 400

        # 3. Validate resume availability
        if not resume_text and not has_file:
            app.logger.warning("Resume input missing")
            return "Error: Please upload or paste your resume.", 400

        # 4. Prevent duplicate input
        if resume_text and has_file:
            app.logger.warning("Duplicate resume input")
            return "Error: Please choose only one resume input method.", 400

        # 5. Validate file extension
        if has_file:
            filename = resume_file.filename

            if not filename.lower().endswith((".pdf", ".docx")):
                app.logger.warning("Unsupported file extension")
                return "Error: Only PDF and DOCX files are allowed.", 400

        else:
            filename = "No file uploaded"

        # Log successful validation
        app.logger.info("Resume validation successful")

        # Return successful response
        return (
            "Validation successful!<br><br>"
            f"Target Job Role: {escape(role)}<br>"
            f"Resume Characters: {len(resume_text)}<br>"
            f"Uploaded File: {escape(filename)}<br>"
            f"Consent: {consent}"
        )

    else:
        return "GET request received successfully!"


# Analysis history
@app.route("/history")
def history():
    return "Analysis History Page"


# Dynamic user route
@app.route("/user/<name>")
def user(name):
    return f"Welcome, {escape(name)}!"


# Dynamic analysis history route
@app.route("/history/<int:analysis_id>")
def view_analysis(analysis_id):
    return f"Viewing Resume Analysis ID: {analysis_id}"


# Handle page not found
@app.errorhandler(404)
def page_not_found(error):
    return "Error: Page not found.", 404


# Handle method not allowed
@app.errorhandler(405)
def method_not_allowed(error):
    return "Error: HTTP method not allowed.", 405


# Handle oversized requests
@app.errorhandler(413)
def request_too_large(error):
    app.logger.warning("Request size limit exceeded")
    return "Error: Request size must not exceed 5 MB.", 413


# Handle internal server errors
@app.errorhandler(500)
def internal_server_error(error):
    return "Error: Something went wrong. Please try again later.", 500


# Start development server
if __name__ == "__main__":
    app.run(debug=True)