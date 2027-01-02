import unittest

from unittest.mock import patch

from ai_service import AIServiceError

from analysis_engine import (
    validate_resume_profile,
    normalize_role_requirements,
    analyze_skill_gaps,
    calculate_match_score,
    prioritize_skill_gaps,
    generate_resume_feedback,
    analyze_resume_core
)


SAMPLE_RESUME = """
Education: B.Tech Computer Science
Skills: Python, SQL, ML
Professional Skills: Communication
Projects: Python Calculator
Currently learning PyTorch
"""


def create_profile():

    return {
        "education": ["B.Tech Computer Science"],
        "technical_skills": ["Python", "SQL", "ML"],
        "professional_skills": ["Communication"],
        "work_experience": [],
        "projects": ["Python Calculator"],
        "certifications": [],
        "achievements": []
    }


def create_requirements():

    return {
        "target_role": "AI Engineer",

        "requirements": [
            {
                "skill": "Python",
                "category": "Programming",
                "priority": "high",
                "reason": "AI application development"
            },
            {
                "skill": "Machine Learning",
                "category": "AI",
                "priority": "high",
                "reason": "Model development"
            },
            {
                "skill": "PyTorch",
                "category": "AI",
                "priority": "medium",
                "reason": "Neural network development"
            },
            {
                "skill": "Docker",
                "category": "DevOps",
                "priority": "low",
                "reason": "Application deployment"
            }
        ]
    }


def create_skill_gaps():

    return analyze_skill_gaps(
        SAMPLE_RESUME,
        create_profile(),
        create_requirements()
    )


class AnalysisEngineTests(unittest.TestCase):

    def test_01_valid_resume_profile(self):

        result = validate_resume_profile(
            create_profile(),
            SAMPLE_RESUME
        )

        self.assertIn(
            "Python",
            result["technical_skills"]
        )

    def test_02_invented_skill_rejected(self):

        profile = create_profile()
        profile["technical_skills"].append("TensorFlow")

        with self.assertRaises(AIServiceError):

            validate_resume_profile(
                profile,
                SAMPLE_RESUME
            )

    def test_03_invented_experience_rejected(self):

        profile = create_profile()
        profile["work_experience"] = [
            "Software Engineer at Google"
        ]

        with self.assertRaises(AIServiceError):

            validate_resume_profile(
                profile,
                SAMPLE_RESUME
            )

    def test_04_duplicate_resume_information(self):

        profile = create_profile()
        profile["technical_skills"].append("Python")

        with self.assertRaises(AIServiceError):

            validate_resume_profile(
                profile,
                SAMPLE_RESUME
            )

    def test_05_missing_experience_allowed(self):

        result = validate_resume_profile(
            create_profile(),
            SAMPLE_RESUME
        )

        self.assertEqual(
            result["work_experience"],
            []
        )

    def test_06_normalize_role_requirements(self):

        role = create_requirements()
        role["requirements"][1]["skill"] = "ML"

        result = normalize_role_requirements(role)

        self.assertEqual(
            result["requirements"][1]["skill"],
            "Machine Learning"
        )

    def test_07_duplicate_role_requirements(self):

        role = create_requirements()

        duplicate = role["requirements"][1].copy()
        duplicate["skill"] = "ML"

        role["requirements"].append(duplicate)

        with self.assertRaises(AIServiceError):

            normalize_role_requirements(role)

    def test_08_total_skill_assessments(self):

        result = create_skill_gaps()

        self.assertEqual(
            len(result["assessments"]),
            4
        )

    def test_09_python_match(self):

        result = create_skill_gaps()

        self.assertEqual(
            result["assessments"][0]["status"],
            "mentioned"
        )

    def test_10_alias_skill_match(self):

        result = create_skill_gaps()

        self.assertEqual(
            result["assessments"][1]["status"],
            "mentioned"
        )

    def test_11_learning_skill_needs_review(self):

        result = create_skill_gaps()

        self.assertEqual(
            result["assessments"][2]["status"],
            "needs_review"
        )

    def test_12_missing_skill(self):

        result = create_skill_gaps()

        self.assertEqual(
            result["assessments"][3]["status"],
            "not_found"
        )

    def test_13_missing_skill_has_no_evidence(self):

        result = create_skill_gaps()

        self.assertEqual(
            result["assessments"][3]["evidence"],
            []
        )

    def test_14_match_score(self):

        result = calculate_match_score(
            create_skill_gaps()
        )

        self.assertEqual(result["score"], 50.0)

    def test_15_matched_count(self):

        result = calculate_match_score(
            create_skill_gaps()
        )

        self.assertEqual(result["matched"], 2)

    def test_16_missing_count(self):

        result = calculate_match_score(
            create_skill_gaps()
        )

        self.assertEqual(result["missing"], 1)

    def test_17_review_count(self):

        result = calculate_match_score(
            create_skill_gaps()
        )

        self.assertEqual(result["needs_review"], 1)

    def test_18_prioritized_gaps(self):

        result = prioritize_skill_gaps(
            create_skill_gaps()
        )

        self.assertEqual(result[0]["skill"], "PyTorch")
        self.assertEqual(result[1]["skill"], "Docker")

    def test_19_resume_strengths(self):

        result = generate_resume_feedback(
            create_skill_gaps()
        )

        self.assertEqual(
            len(result["strengths"]),
            2
        )

    def test_20_resume_weaknesses(self):

        result = generate_resume_feedback(
            create_skill_gaps()
        )

        self.assertEqual(
            len(result["weaknesses"]),
            2
        )

    def test_21_feedback_preserves_evidence(self):

        result = generate_resume_feedback(
            create_skill_gaps()
        )

        self.assertTrue(
            result["strengths"][0]["evidence"]
        )

    @patch("analysis_engine.generate_role_requirements")
    @patch("analysis_engine.extract_resume_profile")
    def test_22_complete_analysis(
        self,
        mock_profile,
        mock_role
    ):

        mock_profile.return_value = {
            "result": create_profile(),
            "metadata": {}
        }

        mock_role.return_value = {
            "result": create_requirements(),
            "metadata": {}
        }

        result = analyze_resume_core(
            SAMPLE_RESUME,
            "AI Engineer"
        )

        self.assertEqual(
            result["match_score"]["score"],
            50.0
        )

        self.assertEqual(
            result["target_role"],
            "AI Engineer"
        )

        self.assertEqual(
            result["metadata"]["api_cost"],
            0
        )

        mock_profile.assert_called_once()
        mock_role.assert_called_once()

    @patch("analysis_engine.extract_resume_profile")
    def test_23_ai_error_propagation(self, mock_profile):

        mock_profile.side_effect = AIServiceError(
            "AI unavailable",
            code="AI_CONNECTION_ERROR",
            status_code=503
        )

        with self.assertRaises(AIServiceError):

            analyze_resume_core(
                SAMPLE_RESUME,
                "AI Engineer"
            )

    def test_24_empty_resume_rejected(self):

        with self.assertRaises(AIServiceError):

            analyze_resume_core("", "AI Engineer")

    def test_25_empty_role_rejected(self):

        with self.assertRaises(AIServiceError):

            analyze_resume_core(SAMPLE_RESUME, "")


if __name__ == "__main__":
    unittest.main(verbosity=2)