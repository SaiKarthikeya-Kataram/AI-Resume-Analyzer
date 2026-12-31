
from flask import Flask, request
from io import BytesIO
from pathlib import Path


app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {".pdf", ".docx"}


@app.route("/")
def home():

    return """
    <!DOCTYPE html>
    <html lang="en">

    <head>
        <meta charset="UTF-8">
        <title>File Upload Practice</title>
    </head>

    <body>

        <h1>ResumeAI - File Upload Practice</h1>

        <form action="/upload"
              method="POST"
              enctype="multipart/form-data">

            <label>Target Job Role:</label>

            <input type="text"
                   name="role"
                   required>

            <br><br>

            <label>Upload Resume:</label>

            <input type="file"
                   name="resume"
                   accept=".pdf,.docx"
                   required>

            <br><br>

            <button type="submit">
                Upload Resume
            </button>

        </form>

    </body>

    </html>
    """


@app.route("/upload", methods=["POST"])
def upload():

    role = request.form.get("role", "").strip()

    resume_file = request.files.get("resume")


    # Validate target role

    if not role:
        return {"error": "Target role is required."}, 400


    # Validate file selection

    if not resume_file or not resume_file.filename:
        return {"error": "Please select a file."}, 400


    # Read file information

    filename = resume_file.filename

    extension = Path(filename).suffix.lower()

    content_type = resume_file.content_type


    # Validate extension

    if extension not in ALLOWED_EXTENSIONS:
        return {"error": "Only PDF and DOCX files are allowed."}, 400


    # Read binary contents

    file_data = resume_file.read()


    # Reject empty files

    if not file_data:
        return {"error": "The uploaded file is empty."}, 400


    # Work with the file in memory

    with BytesIO(file_data) as memory_file:

        initial_position = memory_file.tell()

        signature = memory_file.read(5)

        position_after_read = memory_file.tell()

        memory_file.seek(0)

        reset_position = memory_file.tell()


    # Basic file signature identification

    if file_data.startswith(b"%PDF-"):
        detected_format = "PDF"

    elif file_data.startswith(b"PK\x03\x04"):
        detected_format = "ZIP-based file"

    else:
        detected_format = "Unknown"


    # Return file information

    return {

        "message": "File received successfully",

        "target_role": role,

        "filename": filename,

        "extension": extension,

        "content_type": content_type,

        "file_size_bytes": len(file_data),

        "data_type": type(file_data).__name__,

        "first_five_bytes_hex": signature.hex(" "),

        "detected_format": detected_format,

        "initial_position": initial_position,

        "position_after_read": position_after_read,

        "reset_position": reset_position,

        "permanently_saved": False,

        "text_extraction": "Not implemented yet"

    }


@app.errorhandler(413)
def file_too_large(error):

    return {
        "error": "Request size must not exceed 5 MiB."
    }, 413


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=False
    )
