import unittest

from unittest.mock import patch

from pydantic import ValidationError

from ai_service import AIServiceError

from career_engine import (
    CareerRecommendationsResponse,
    ProjectRecommendationsResponse,
    InterviewPreparationResponse,
    ResumeImprovementsResponse,
    validate_core_analysis,
    prepare_career_context,
    validate_unique_items,
    validate_project_recommendations,
    generate_career_recommendations,
    generate_career_roadmap,
    generate_project_recommendations,
    generate_interview_preparation,
    generate_resume_improvements,
    generate_career_guidance
)


# ==========================================
# SYNTHETIC TEST DATA
# ==========================================

def create_core_analysis():

    return {
        "target_role": "AI Engineer",

        "resume_profile": {
            "education": ["B.Tech Computer Science"],
            "technical_skills": ["Python"],
            "professional_skills": [],
            "work_experience": [],
            "projects": ["Python Calculator"],
            "certifications": [],
            "achievements": []
        },

        "role_requirements": {
            "target_role": "AI Engineer",

            "requirements": [
                {
                    "skill": "Python",
                    "category": "Programming",
                    "priority": "high",
                    "reason": "Application development"
                },
                {
                    "skill": "Machine Learning",
                    "category": "AI",
                    "priority": "high",
                    "reason": "Model development"
                }
            ]
        },

        "skill_gap_analysis": {
            "assessments": [
                {
                    "skill": "Python",
                    "category": "Programming",
                    "priority": "high",
                    "status": "mentioned",
                    "evidence": ["Skills: Python"]
                },
                {
                    "skill": "Machine Learning",
                    "category": "AI",
                    "priority": "high",
                    "status": "not_found",
                    "evidence": []
                }
            ]
        },

        "match_score": {
            "total_required": 2,
            "matched": 1,
            "missing": 1,
            "needs_review": 0,
            "score": 50.0
        }
    }


def create_recommendations():

    return {
        "career_recommendations": [
            {
                "title": "Build ML foundations",
                "recommendation": (
                    "Learn supervised machine learning."
                ),
                "priority": "high"
            }
        ]
    }


def create_roadmap():

    return {
        "stages": [
            {
                "stage_number": 1,
                "title": "Machine Learning Basics",
                "duration_weeks": 3,
                "priority": "high",
                "topics": [
                    "Regression",
                    "Classification"
                ],
                "milestone": (
                    "Train and evaluate a classification model."
                )
            },
            {
                "stage_number": 2,
                "title": "Model Deployment",
                "duration_weeks": 2,
                "priority": "medium",
                "topics": ["Flask", "REST APIs"],
                "milestone": "Deploy a prediction API."
            }
        ]
    }


def create_projects():

    return {
        "project_recommendations": [
            {
                "title": "Customer Churn Prediction",
                "description": (
                    "Build a classification model."
                ),
                "difficulty": "beginner",
                "technologies": [
                    "Python",
                    "Scikit-learn"
                ],
                "skills_developed": [
                    "Machine Learning"
                ],
                "estimated_weeks": 2,
                "expected_outcome": (
                    "A tested classification model."
                )
            }
        ]
    }


def create_interview():

    return {
        "interview_questions": [
            {
                "question": (
                    "What is supervised learning?"
                ),
                "category": "technical",
                "difficulty": "beginner",
                "related_skill": "Machine Learning",
                "answer_guidance": [
                    "Explain labeled training data.",
                    "Give a classification example."
                ]
            }
        ]
    }


def create_improvements():

    return {
        "resume_improvements": [
            {
                "section": "Projects",
                "issue": "Limited project detail",
                "suggestion": (
                    "Describe genuine technologies and outcomes."
                ),
                "priority": "high"
            }
        ]
    }


def mock_response(result):

    return {
        "result": result,

        "metadata": {
            "input_tokens": 200,
            "output_tokens": 100,
            "response_time": 5.0,
            "api_cost": 0
        }
    }


# ==========================================
# COMBINED SOFTWARE TESTS
# ==========================================

class CareerEngineTests(unittest.TestCase):

    def test_01_valid_core_analysis(self):

        result = validate_core_analysis(
            create_core_analysis()
        )

        self.assertEqual(
            result["target_role"],
            "AI Engineer"
        )

    def test_02_invalid_core_type(self):

        with self.assertRaises(AIServiceError):

            validate_core_analysis("invalid")

    def test_03_missing_core_fields(self):

        with self.assertRaises(AIServiceError):

            validate_core_analysis({})

    def test_04_role_mismatch(self):

        core = create_core_analysis()
        core["target_role"] = "Data Engineer"

        with self.assertRaises(AIServiceError):

            validate_core_analysis(core)

    def test_05_invalid_match_score(self):

        core = create_core_analysis()
        core["match_score"]["score"] = 90.0

        with self.assertRaises(AIServiceError):

            validate_core_analysis(core)

    def test_06_prepare_context(self):

        result = prepare_career_context(
            create_core_analysis()
        )

        self.assertEqual(
            result["target_role"],
            "AI Engineer"
        )

    def test_07_documented_skills(self):

        result = prepare_career_context(
            create_core_analysis()
        )

        self.assertEqual(
            result["documented_skills"],
            ["Python"]
        )

    def test_08_skill_gaps(self):

        result = prepare_career_context(
            create_core_analysis()
        )

        self.assertEqual(
            result["skill_gaps"][0]["skill"],
            "Machine Learning"
        )

    def test_09_existing_projects(self):

        result = prepare_career_context(
            create_core_analysis()
        )

        self.assertEqual(
            result["existing_projects"],
            ["Python Calculator"]
        )

    def test_10_no_raw_resume_in_context(self):

        result = prepare_career_context(
            create_core_analysis()
        )

        self.assertNotIn("resume_text", result)

    def test_11_career_schema(self):

        result = CareerRecommendationsResponse.model_validate(
            create_recommendations()
        )

        self.assertEqual(
            len(result.career_recommendations),
            1
        )

    def test_12_invalid_career_priority(self):

        data = create_recommendations()

        data["career_recommendations"][0][
            "priority"
        ] = "urgent"

        with self.assertRaises(ValidationError):

            CareerRecommendationsResponse.model_validate(
                data
            )

    def test_13_project_schema(self):

        result = ProjectRecommendationsResponse.model_validate(
            create_projects()
        )

        self.assertEqual(
            len(result.project_recommendations),
            1
        )

    def test_14_invalid_project_duration(self):

        data = create_projects()

        data["project_recommendations"][0][
            "estimated_weeks"
        ] = 0

        with self.assertRaises(ValidationError):

            ProjectRecommendationsResponse.model_validate(
                data
            )

    def test_15_interview_schema(self):

        result = InterviewPreparationResponse.model_validate(
            create_interview()
        )

        self.assertEqual(
            len(result.interview_questions),
            1
        )

    def test_16_invalid_interview_category(self):

        data = create_interview()

        data["interview_questions"][0][
            "category"
        ] = "unknown"

        with self.assertRaises(ValidationError):

            InterviewPreparationResponse.model_validate(
                data
            )

    def test_17_resume_improvement_schema(self):

        result = ResumeImprovementsResponse.model_validate(
            create_improvements()
        )

        self.assertEqual(
            len(result.resume_improvements),
            1
        )

    def test_18_duplicate_recommendations(self):

        items = [
            {"title": "Learn ML"},
            {"title": "learn ml"}
        ]

        with self.assertRaises(AIServiceError):

            validate_unique_items(items, "title")

    def test_19_existing_project_rejected(self):

        projects = [
            {"title": "Python Calculator"}
        ]

        with self.assertRaises(AIServiceError):

            validate_project_recommendations(
                projects,
                ["Python Calculator"]
            )

    def test_20_new_project_accepted(self):

        projects = [
            {"title": "Churn Prediction"}
        ]

        result = validate_project_recommendations(
            projects,
            ["Python Calculator"]
        )

        self.assertEqual(result, projects)

    @patch("career_engine.execute_ai_task")
    def test_21_career_ai_task(self, mock_ai):

        mock_ai.return_value = mock_response(
            create_recommendations()
        )

        context = prepare_career_context(
            create_core_analysis()
        )

        generate_career_recommendations(context)

        self.assertEqual(
            mock_ai.call_args.kwargs["task"],
            "career_recommendations"
        )

    @patch("career_engine.execute_ai_task")
    def test_22_roadmap_ai_task(self, mock_ai):

        mock_ai.return_value = mock_response(
            create_roadmap()
        )

        context = prepare_career_context(
            create_core_analysis()
        )

        generate_career_roadmap(context)

        self.assertEqual(
            mock_ai.call_args.kwargs["task"],
            "career_roadmap"
        )

    @patch("career_engine.execute_ai_task")
    def test_23_project_ai_task(self, mock_ai):

        mock_ai.return_value = mock_response(
            create_projects()
        )

        context = prepare_career_context(
            create_core_analysis()
        )

        generate_project_recommendations(context)

        self.assertEqual(
            mock_ai.call_args.kwargs["task"],
            "project_recommendations"
        )

    @patch("career_engine.execute_ai_task")
    def test_24_interview_ai_task(self, mock_ai):

        mock_ai.return_value = mock_response(
            create_interview()
        )

        context = prepare_career_context(
            create_core_analysis()
        )

        generate_interview_preparation(context)

        self.assertEqual(
            mock_ai.call_args.kwargs["task"],
            "interview_preparation"
        )

    @patch("career_engine.execute_ai_task")
    def test_25_improvement_ai_task(self, mock_ai):

        mock_ai.return_value = mock_response(
            create_improvements()
        )

        context = prepare_career_context(
            create_core_analysis()
        )

        generate_resume_improvements(context)

        self.assertEqual(
            mock_ai.call_args.kwargs["task"],
            "resume_improvements"
        )

    @patch("career_engine.execute_ai_task")
    def test_26_complete_pipeline(self, mock_ai):

        mock_ai.side_effect = [
            mock_response(create_recommendations()),
            mock_response(create_roadmap()),
            mock_response(create_projects()),
            mock_response(create_interview()),
            mock_response(create_improvements())
        ]

        result = generate_career_guidance(
            create_core_analysis()
        )

        self.assertEqual(mock_ai.call_count, 5)

        self.assertEqual(
            result["target_role"],
            "AI Engineer"
        )

        self.assertEqual(
            result["roadmap_summary"]["total_stages"],
            2
        )

        self.assertEqual(
            result["roadmap_summary"][
                "estimated_total_weeks"
            ],
            5
        )

        self.assertEqual(
            result["metadata"]["api_cost"],
            0
        )

        self.assertEqual(
            result["metadata"]["input_tokens"],
            1000
        )

        self.assertEqual(
            result["metadata"]["output_tokens"],
            500
        )

    @patch("career_engine.execute_ai_task")
    def test_27_ai_error_propagation(self, mock_ai):

        mock_ai.side_effect = AIServiceError(
            "AI unavailable",
            code="AI_CONNECTION_ERROR",
            status_code=503
        )

        with self.assertRaises(AIServiceError):

            generate_career_guidance(
                create_core_analysis()
            )

    def test_28_no_skill_gaps_allowed(self):

        core = create_core_analysis()

        assessment = core[
            "skill_gap_analysis"
        ]["assessments"][1]

        assessment["status"] = "mentioned"

        assessment["evidence"] = [
            "Skills: Machine Learning"
        ]

        core["match_score"] = {
            "total_required": 2,
            "matched": 2,
            "missing": 0,
            "needs_review": 0,
            "score": 100.0
        }

        result = prepare_career_context(core)

        self.assertEqual(
            result["skill_gaps"],
            []
        )

    def test_29_dynamic_target_role(self):

        core = create_core_analysis()

        core["target_role"] = "Backend Developer"

        core["role_requirements"][
            "target_role"
        ] = "Backend Developer"

        result = prepare_career_context(core)

        self.assertEqual(
            result["target_role"],
            "Backend Developer"
        )

    def test_30_uncertain_skill_excluded(self):

        core = create_core_analysis()

        assessment = core[
            "skill_gap_analysis"
        ]["assessments"][0]

        assessment["status"] = "needs_review"

        assessment["evidence"] = [
            "Currently learning Python"
        ]

        core["match_score"] = {
            "total_required": 2,
            "matched": 0,
            "missing": 1,
            "needs_review": 1,
            "score": 0.0
        }

        result = prepare_career_context(core)

        self.assertNotIn(
            "Python",
            result["documented_skills"]
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)