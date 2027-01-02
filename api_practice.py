
import json


def mock_ai_api(request_data):
    response = {
        "status": "success",
        "target_role": request_data["target_role"],
        "identified_skills": ["Python", "Flask", "SQL"],
        "suggested_skills": ["Machine Learning", "Deep Learning"],
        "recommendation": "Build a machine learning project."
    }

    return response


# Prepare API request
request_data = {
    "resume_text": "Skills: Python, Flask, SQL",
    "target_role": "AI Engineer",
    "instruction": "Analyze the resume and suggest skills."
}

print("API REQUEST:")
print(json.dumps(request_data, indent=4))

# Simulate sending the request
response = mock_ai_api(request_data)

print("\nAPI RESPONSE (SIMULATED):")
print(json.dumps(response, indent=4))

# Access response data
print("\nIdentified Skills:")

for skill in response["identified_skills"]:
    print("-", skill)

print("\nRecommended Skills:")

for skill in response["suggested_skills"]:
    print("-", skill)
