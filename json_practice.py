
import json


# 1. Prepare sample resume analysis data
analysis = {
    "target_role": "AI Engineer",
    "identified_skills": ["Python", "Flask", "SQL"],
    "skill_gaps": ["Machine Learning", "Deep Learning"],
    "match_score": 65,
    "career_roadmap": [
        {
            "step": 1,
            "topic": "Machine Learning"
        },
        {
            "step": 2,
            "topic": "Deep Learning"
        }
    ],
    "recommended_projects": [
        "AI Text Detector",
        "Machine Learning Prediction System"
    ],
    "interview_questions": [
        "What is Machine Learning?",
        "What is a Transformer?"
    ],
    "success": True,
    "error": None,
    "simulated": True
}


# 2. Convert Python dictionary into JSON
json_response = json.dumps(analysis, indent=4)

print("JSON RESPONSE:")
print(json_response)

print("\nJSON data type:", type(json_response).__name__)


# 3. Convert JSON back into Python dictionary
parsed_data = json.loads(json_response)

print("Parsed data type:", type(parsed_data).__name__)


# 4. Access individual fields
print("\nTARGET ROLE:")
print(parsed_data["target_role"])

print("\nIDENTIFIED SKILLS:")
for skill in parsed_data["identified_skills"]:
    print("-", skill)

print("\nSKILL GAPS:")
for skill in parsed_data["skill_gaps"]:
    print("-", skill)

print("\nDEMO MATCH SCORE:")
print(f'{parsed_data["match_score"]}%')

print("\nCAREER ROADMAP:")
for item in parsed_data["career_roadmap"]:
    print(f'{item["step"]}. {item["topic"]}')

print("\nRECOMMENDED PROJECTS:")
for project in parsed_data["recommended_projects"]:
    print("-", project)

print("\nINTERVIEW QUESTIONS:")
for question in parsed_data["interview_questions"]:
    print("-", question)


# 5. Handle invalid JSON
invalid_json = '{"target_role": "AI Engineer",}'

try:
    json.loads(invalid_json)

except json.JSONDecodeError:
    print("\nInvalid JSON handled successfully.")


# 6. Verify conversion
assert analysis == parsed_data

print("\nJSON conversion verified successfully.")
