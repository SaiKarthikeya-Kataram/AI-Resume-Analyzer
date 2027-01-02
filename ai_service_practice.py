
import json

from ai_service import (
    AIServiceError,
    ResumeAnalysis,
    validate_ai_input,
    build_messages,
    get_model_options,
    validate_ai_response,
    analyze_resume
)


sample_resume = """
Name: Sample Candidate
Education: B.Tech Computer Science

Technical Skills:
Python, Flask, SQL, Git

Projects:
- Python Calculator
- Password Manager
- AI-Powered Resume Analyzer
"""

target_role = "AI Engineer"


def main():

    # ======================================
    # TEST 1: INPUT VALIDATION
    # ======================================

    print("=" * 50)
    print("TEST 1: INPUT VALIDATION")
    print("=" * 50)

    resume, role = validate_ai_input(
        sample_resume,
        target_role
    )

    assert resume
    assert role == "AI Engineer"

    print("Valid input accepted.")


    # ======================================
    # TEST 2: INVALID INPUT REJECTION
    # ======================================

    print("\nTEST 2: INVALID INPUT REJECTION")

    invalid_inputs = [
        ("", "AI Engineer"),
        ("Python", ""),
        (None, "AI Engineer"),
        ("Python", None),
        ("Python", "A" * 101),
        ("A" * 6001, "AI Engineer")
    ]

    for number, (text, role) in enumerate(
        invalid_inputs, start=1
    ):

        try:
            validate_ai_input(text, role)

        except AIServiceError as error:
            print(
                f"Invalid input {number}: "
                f"Rejected ({error.code})"
            )

        else:
            raise AssertionError(
                "Invalid input was accepted."
            )


    # ======================================
    # TEST 3: MESSAGE CONSTRUCTION
    # ======================================

    print("\nTEST 3: MESSAGE CONSTRUCTION")

    messages = build_messages(
        sample_resume,
        target_role
    )

    assert messages[0]["role"] == "system"
    assert messages[1]["role"] == "user"

    user_data = json.loads(
        messages[1]["content"]
    )

    assert user_data["resume_text"] == sample_resume
    assert user_data["target_role"] == target_role

    print("Message construction passed.")


    # ======================================
    # TEST 4: MODEL OPTIONS
    # ======================================

    print("\nTEST 4: MODEL OPTIONS")

    options = get_model_options()

    assert options["num_ctx"] == 4096
    assert options["temperature"] == 0.2

    print(json.dumps(options, indent=4))


    # ======================================
    # TEST 5: RESPONSE SCHEMA
    # ======================================

    print("\nTEST 5: RESPONSE SCHEMA")

    schema = ResumeAnalysis.model_json_schema()

    assert "identified_skills" in schema["properties"]
    assert "skill_gaps" in schema["properties"]

    print("Response schema generated successfully.")


    # ======================================
    # TEST 6: RESPONSE VALIDATION
    # ======================================

    print("\nTEST 6: RESPONSE VALIDATION")

    valid_response = {
        "target_role": "AI Engineer",
        "identified_skills": [
            "Python",
            "Flask",
            "SQL",
            "Git"
        ],
        "skill_gaps": [
            "Machine Learning",
            "PyTorch",
            "TensorFlow"
        ],
        "career_recommendation": (
            "Build practical machine learning projects."
        )
    }

    validated = validate_ai_response(
        json.dumps(valid_response),
        target_role
    )

    assert validated == valid_response

    print("Valid AI response accepted.")


    # ======================================
    # TEST 7: INVALID RESPONSE REJECTION
    # ======================================

    print("\nTEST 7: INVALID RESPONSE REJECTION")

    invalid_responses = [
        "Invalid JSON",

        json.dumps({
            "target_role": "AI Engineer"
        }),

        json.dumps({
            **valid_response,
            "target_role": "Backend Developer"
        }),

        json.dumps({
            **valid_response,
            "identified_skills": ["Python", "python"]
        }),

        json.dumps({
            **valid_response,
            "identified_skills": [""]
        }),

        json.dumps({
            **valid_response,
            "skill_gaps": ["Python", "PyTorch"]
        })
    ]

    for number, raw_response in enumerate(
        invalid_responses, start=1
    ):

        try:
            validate_ai_response(
                raw_response,
                target_role
            )

        except AIServiceError as error:
            print(
                f"Invalid response {number}: "
                f"Rejected ({error.code})"
            )

        else:
            raise AssertionError(
                "Invalid response was accepted."
            )


    # ======================================
    # TEST 8: REAL AI SERVICE REQUEST
    # ======================================

    print("\n" + "=" * 50)
    print("TEST 8: REAL AI SERVICE REQUEST")
    print("=" * 50)

    print("Generating resume analysis...")

    result = analyze_resume(
        sample_resume,
        target_role
    )

    assert result["success"] is True
    assert result["analysis"]["target_role"] == target_role
    assert result["metadata"]["local_inference"] is True
    assert result["metadata"]["api_cost"] == 0

    print(json.dumps(result, indent=4))

    print("\n" + "=" * 50)
    print("All 8 AI service stages passed successfully.")
    print("API Cost: Rs. 0")
    print("=" * 50)


if __name__ == "__main__":
    main()
