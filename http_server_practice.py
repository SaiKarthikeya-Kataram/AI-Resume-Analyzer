
from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "running"
    }), 200


@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON data"
        }), 400

    resume_text = data.get("resume_text")
    target_role = data.get("target_role")

    if (
        not isinstance(resume_text, str)
        or not resume_text.strip()
        or not isinstance(target_role, str)
        or not target_role.strip()
    ):
        return jsonify({
            "error": "Resume text and target role are required"
        }), 400

    return jsonify({
        "status": "success",
        "target_role": target_role,
        "identified_skills": ["Python", "Flask", "SQL"],
        "suggested_skills": ["Machine Learning"],
        "simulated": True
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
