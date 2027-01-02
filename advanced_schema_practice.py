

import json

from analysis_schemas import CompleteResumeAnalysis


def create_sample_analysis():

    return {
        "target_role": "AI Engineer",

        "resume_profile": {
            "education": [
                "B.Tech Computer Science"
            ],
            "technical_skills": [
                "Python",
                "SQL",
                "Flask"
            ],
            "professional_skills": [
                "Communication"
            ],
            "work_experience": [],
            "projects": [
                "Python Calculator"
            ],
            "certifications": [],
            "achievements": []
        },

        "role_requirements": {
            "target_role": "AI Engineer",

            "requirements": [
                {
                    "skill": "Python",
                    "category": "Programming Languages",
                    "priority": "high",
                    "reason": "Used in AI development."
                },
                {
                    "skill": "Machine Learning",
                    "category": "AI and Machine Learning",
                    "priority": "high",
                    "reason": "Needed for predictive models."
                },
                {
                    "skill": "PyTorch",
                    "category": "AI and Machine Learning",
                    "priority": "medium",
                    "reason": "Used for deep learning."
                },
                {
                    "skill": "SQL",
                    "category": "Databases",
                    "priority": "medium",
                    "reason": "Useful for working with data."
                }
            ]
        },

        "skill_gap_analysis": {
            "assessments": [
                {
                    "skill": "Python",
                    "category": "Programming Languages",
                    "priority": "high",
                    "status": "mentioned",
                    "evidence": ["Skills: Python"]
                },
                {
                    "skill": "Machine Learning",
                    "category": "AI and Machine Learning",
                    "priority": "high",
                    "status": "not_found",
                    "evidence": []
                },
                {
                    "skill": "PyTorch",
                    "category": "AI and Machine Learning",
                    "priority": "medium",
                    "status": "not_found",
                    "evidence": []
                },
                {
                    "skill": "SQL",
                    "category": "Databases",
                    "priority": "medium",
                    "status": "mentioned",
                    "evidence": ["Skills: SQL"]
                }
            ]
        },

        "match_score": {
            "total_required": 4,
            "matched": 2,
            "missing": 2,
            "needs_review": 0,
            "score": 50.0
        },

        "feedback": {
            "strengths": [
                {
                    "title": "Programming foundation",
                    "explanation": "Python is documented.",
                    "evidence": ["Skills: Python"]
                }
            ],
            "weaknesses": [
                {
                    "title": "Limited ML evidence",
                    "explanation": (
                        "Machine Learning is not documented."
                    ),
                    "evidence": []
                }
            ]
        },

        "career_roadmap": {
            "stages": [
                {
                    "stage_number": 1,
                    "title": "Machine Learning Fundamentals",
                    "duration_weeks": 3,
                    "priority": "high",
                    "topics": [
                        "Supervised Learning",
                        "Model Evaluation"
                    ],
                    "milestone": (
                        "Build and evaluate a classification model."
                    )
                },
                {
                    "stage_number": 2,
                    "title": "Deep Learning Fundamentals",
                    "duration_weeks": 3,
                    "priority": "medium",
                    "topics": [
                        "Neural Networks",
                        "PyTorch"
                    ],
                    "milestone": (
                        "Train a basic neural network."
                    )
                }
            ]
        },

        "project_recommendations": [
            {
                "title": "Customer Churn Prediction",
                "description": (
                    "Predict customer churn using a public dataset."
                ),
                "difficulty": "beginner",
                "technologies": [
                    "Python",
                    "Pandas",
                    "Scikit-learn"
                ],
                "skills_developed": [
                    "Machine Learning",
                    "Model Evaluation"
                ],
                "estimated_weeks": 2,
                "expected_outcome": (
                    "A documented classification project."
                )
            }
        ],

        "interview_questions": [
            {
                "question": (
                    "What is supervised learning?"
                ),
                "category": "technical",
                "difficulty": "beginner",
                "related_skill": "Machine Learning",
                "answer_guidance": [
                    "Explain labelled training data.",
                    "Describe classification and regression."
                ]
            },
            {
                "question": (
                    "Describe a challenge in a project."
                ),
                "category": "behavioral",
                "difficulty": "beginner",
                "related_skill": "Problem Solving",
                "answer_guidance": [
                    "Choose a genuine project experience.",
                    "Explain the situation and your actions."
                ]
            }
        ],

        "resume_improvements": [
            {
                "section": "Projects",
                "issue": (
                    "Project descriptions lack detail."
                ),
                "suggestion": (
                    "Describe technologies and actual outcomes."
                ),
                "priority": "high"
            }
        ],

        "career_recommendations": [
            {
                "title": "Build ML foundations",
                "recommendation": (
                    "Complete practical machine learning projects."
                ),
                "priority": "high"
            }
        ]
    }


def main():

    print("=" * 60)
    print("RESUMEAI - ADVANCED STRUCTURED SCHEMA")
    print("=" * 60)

    sample = create_sample_analysis()

    # Validate the complete nested response.

    analysis = CompleteResumeAnalysis.model_validate(
        sample
    )

    print("\nComplete Analysis Validation: PASSED")

    # Convert the model into a Python dictionary.

    result = analysis.model_dump()

    print("\nValidated Analysis:")

    print(
        json.dumps(
            result,
            indent=4,
            ensure_ascii=False
        )
    )

    # Generate the JSON schema.

    schema = (
        CompleteResumeAnalysis.model_json_schema()
    )

    print("\nJSON Schema Generation: PASSED")

    print(
        f"Top-Level Fields: "
        f"{len(schema['properties'])}"
    )

    print("\n" + "=" * 60)
    print("ANALYSIS SUMMARY")
    print("=" * 60)

    print(f"Target Role: {analysis.target_role}")

    print(
        f"Match Score: "
        f"{analysis.match_score.score:.2f}%"
    )

    print(
        f"Required Skills: "
        f"{analysis.match_score.total_required}"
    )

    print(
        f"Matched Skills: "
        f"{analysis.match_score.matched}"
    )

    print(
        f"Missing Skills: "
        f"{analysis.match_score.missing}"
    )

    print(
        f"Roadmap Stages: "
        f"{len(analysis.career_roadmap.stages)}"
    )

    print(
        f"Project Recommendations: "
        f"{len(analysis.project_recommendations)}"
    )

    print(
        f"Interview Questions: "
        f"{len(analysis.interview_questions)}"
    )

    print(
        f"Resume Improvements: "
        f"{len(analysis.resume_improvements)}"
    )

    print("\nCross-Field Validation: PASSED")
    print("Additional AI Requests: 0")
    print("AI API Charges: INR 0")

    print("=" * 60)


if __name__ == "__main__":
    main()