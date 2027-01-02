import unittest
import time

from unittest.mock import patch

from ai_service import AIServiceError
from resume_privacy import PrivacyError

from complete_analysis import (
    combine_analysis,
    validate_complete_analysis,
    create_legacy_analysis,
    filter_output_privacy,
    build_metadata,
    analyze_resume_completely
)

from test_career_engine import (
    create_core_analysis,
    create_recommendations,
    create_roadmap,
    create_projects,
    create_interview,
    create_improvements
)


# ==========================================
# SYNTHETIC TEST DATA
# ==========================================

def create_task():

    return {
        "input_tokens": 200,
        "output_tokens": 100,
        "attempts": 1,
        "retries": 0,
        "api_cost": 0
    }


def create_core():

    core = create_core_analysis()

    core["feedback"] = {
        "strengths": [
            {
                "title": "Python evidence",
                "explanation": "Python is documented.",
                "evidence": ["Skills: Python"]
            }
        ],
        "weaknesses": [
            {
                "title": "ML improvement area",
                "explanation": "Learn machine learning.",
                "evidence": []
            }
        ]
    }

    core["metadata"] = {
        "ai_tasks": [
            create_task(),
            create_task()
        ]
    }

    return core


def create_guidance():

    return {
        "target_role": "AI Engineer",

        "career_recommendations": (
            create_recommendations()[
                "career_recommendations"
            ]
        ),

        "career_roadmap": create_roadmap(),

        "project_recommendations": (
            create_projects()[
                "project_recommendations"
            ]
        ),

        "interview_questions": (
            create_interview()[
                "interview_questions"
            ]
        ),

        "resume_improvements": (
            create_improvements()[
                "resume_improvements"
            ]
        ),

        "metadata": {
            "ai_tasks": [
                create_task()
                for _ in range(5)
            ]
        }
    }


# ==========================================
# COMPLETE ANALYSIS TESTS
# ==========================================

class CompleteAnalysisTests(unittest.TestCase):

    # ======================================
    # ANALYSIS COMBINATION AND VALIDATION
    # ======================================

    def test_01_combine_analysis(self):

        result = combine_analysis(
            create_core(),
            create_guidance()
        )

        self.assertEqual(len(result), 11)

    def test_02_target_role(self):

        result = combine_analysis(
            create_core(),
            create_guidance()
        )

        self.assertEqual(
            result["target_role"],
            "AI Engineer"
        )

    def test_03_role_mismatch(self):

        guidance = create_guidance()

        guidance["target_role"] = "Data Engineer"

        with self.assertRaises(AIServiceError):

            combine_analysis(
                create_core(),
                guidance
            )

    def test_04_missing_field(self):

        result = combine_analysis(
            create_core(),
            create_guidance()
        )

        del result["career_roadmap"]

        with self.assertRaises(AIServiceError):

            validate_complete_analysis(result)

    def test_05_unexpected_field(self):

        result = combine_analysis(
            create_core(),
            create_guidance()
        )

        result["unexpected"] = True

        with self.assertRaises(AIServiceError):

            validate_complete_analysis(result)

    def test_06_invalid_score(self):

        result = combine_analysis(
            create_core(),
            create_guidance()
        )

        result["match_score"]["score"] = 99.0

        with self.assertRaises(AIServiceError):

            validate_complete_analysis(result)

    # ======================================
    # BACKWARD COMPATIBILITY TESTS
    # ======================================

    def test_07_legacy_analysis(self):

        result = combine_analysis(
            create_core(),
            create_guidance()
        )

        legacy = create_legacy_analysis(result)

        self.assertEqual(
            legacy["identified_skills"],
            ["Python"]
        )

    def test_08_legacy_skill_gaps(self):

        result = combine_analysis(
            create_core(),
            create_guidance()
        )

        legacy = create_legacy_analysis(result)

        self.assertEqual(
            legacy["skill_gaps"],
            ["Machine Learning"]
        )

    def test_09_legacy_recommendation(self):

        result = combine_analysis(
            create_core(),
            create_guidance()
        )

        legacy = create_legacy_analysis(result)

        self.assertTrue(
            legacy["career_recommendation"]
        )

    # ======================================
    # OUTPUT PRIVACY TESTS
    # ======================================

    def test_10_output_email_redaction(self):

        result = filter_output_privacy(
            "Contact test@example.com"
        )

        self.assertNotIn(
            "test@example.com",
            result
        )

        self.assertIn("Contact", result)

    def test_11_nested_privacy_filter(self):

        data = {
            "items": [
                {
                    "description": (
                        "Contact test@example.com"
                    )
                }
            ]
        }

        result = filter_output_privacy(data)

        self.assertNotIn(
            "test@example.com",
            str(result)
        )

        self.assertIn(
            "Contact",
            result["items"][0]["description"]
        )

    def test_12_preserve_numbers(self):

        self.assertEqual(
            filter_output_privacy(50.0),
            50.0
        )

    def test_13_preserve_boolean(self):

        self.assertIs(
            filter_output_privacy(True),
            True
        )

    # ======================================
    # PERFORMANCE METADATA TESTS
    # ======================================

    def test_14_total_ai_tasks(self):

        result = build_metadata(
            create_core(),
            create_guidance(),
            time.perf_counter(),
            {}
        )

        self.assertEqual(
            result["total_ai_tasks"],
            7
        )

    def test_15_input_tokens(self):

        result = build_metadata(
            create_core(),
            create_guidance(),
            time.perf_counter(),
            {}
        )

        self.assertEqual(
            result["input_tokens"],
            1400
        )

    def test_16_output_tokens(self):

        result = build_metadata(
            create_core(),
            create_guidance(),
            time.perf_counter(),
            {}
        )

        self.assertEqual(
            result["output_tokens"],
            700
        )

    def test_17_total_tokens(self):

        result = build_metadata(
            create_core(),
            create_guidance(),
            time.perf_counter(),
            {}
        )

        self.assertEqual(
            result["total_tokens"],
            2100
        )

    def test_18_zero_api_cost(self):

        result = build_metadata(
            create_core(),
            create_guidance(),
            time.perf_counter(),
            {}
        )

        self.assertEqual(
            result["api_cost"],
            0
        )

    # ======================================
    # CONSENT AND INPUT VALIDATION TESTS
    # ======================================

    @patch("complete_analysis.analyze_resume_core")
    def test_19_missing_consent(self, mock_core):

        with self.assertRaises(PrivacyError):

            analyze_resume_completely(
                "Skills: Python",
                "AI Engineer",
                consent=False
            )

        mock_core.assert_not_called()

    @patch("complete_analysis.analyze_resume_core")
    def test_20_empty_resume(self, mock_core):

        with self.assertRaises(AIServiceError):

            analyze_resume_completely(
                "",
                "AI Engineer",
                consent=True
            )

        mock_core.assert_not_called()

    @patch("complete_analysis.analyze_resume_core")
    def test_21_empty_role(self, mock_core):

        with self.assertRaises(AIServiceError):

            analyze_resume_completely(
                "Skills: Python",
                "",
                consent=True
            )

        mock_core.assert_not_called()

    # ======================================
    # COMPLETE PIPELINE TESTS
    # ======================================

    @patch("complete_analysis.generate_career_guidance")
    @patch("complete_analysis.analyze_resume_core")
    def test_22_complete_pipeline(
        self,
        mock_core,
        mock_guidance
    ):

        mock_core.return_value = create_core()

        mock_guidance.return_value = create_guidance()

        result = analyze_resume_completely(
            "Skills: Python",
            "AI Engineer",
            consent=True
        )

        self.assertIn("analysis", result)

        self.assertIn("advanced_analysis", result)

        self.assertIn("metadata", result)

        self.assertEqual(
            result["advanced_analysis"][
                "match_score"
            ]["score"],
            50.0
        )

        self.assertEqual(
            result["advanced_analysis"]["target_role"],
            "AI Engineer"
        )

        self.assertEqual(
            result["analysis"]["identified_skills"],
            ["Python"]
        )

        self.assertEqual(
            result["metadata"]["total_ai_tasks"],
            7
        )

        mock_core.assert_called_once()

        mock_guidance.assert_called_once()

    @patch("complete_analysis.generate_career_guidance")
    @patch("complete_analysis.analyze_resume_core")
    def test_23_input_privacy(
        self,
        mock_core,
        mock_guidance
    ):

        mock_core.return_value = create_core()

        mock_guidance.return_value = create_guidance()

        analyze_resume_completely(
            "Email: test@example.com\nSkills: Python",
            "AI Engineer",
            consent=True
        )

        sent_resume = mock_core.call_args.args[0]

        self.assertNotIn(
            "test@example.com",
            sent_resume
        )

        self.assertIn(
            "Skills: Python",
            sent_resume
        )

    # ======================================
    # AI ERROR HANDLING TESTS
    # ======================================

    @patch("complete_analysis.generate_career_guidance")
    @patch("complete_analysis.analyze_resume_core")
    def test_24_core_failure(
        self,
        mock_core,
        mock_guidance
    ):

        mock_core.side_effect = AIServiceError(
            "AI unavailable",
            code="AI_CONNECTION_ERROR",
            status_code=503
        )

        with self.assertRaises(AIServiceError) as error:

            analyze_resume_completely(
                "Skills: Python",
                "AI Engineer",
                consent=True
            )

        self.assertEqual(
            error.exception.code,
            "AI_CONNECTION_ERROR"
        )

        mock_core.assert_called_once()

        mock_guidance.assert_not_called()

    @patch("complete_analysis.generate_career_guidance")
    @patch("complete_analysis.analyze_resume_core")
    def test_25_guidance_failure(
        self,
        mock_core,
        mock_guidance
    ):

        mock_core.return_value = create_core()

        mock_guidance.side_effect = AIServiceError(
            "AI unavailable",
            code="AI_CONNECTION_ERROR",
            status_code=503
        )

        with self.assertRaises(AIServiceError) as error:

            analyze_resume_completely(
                "Skills: Python",
                "AI Engineer",
                consent=True
            )

        self.assertEqual(
            error.exception.code,
            "AI_CONNECTION_ERROR"
        )

        mock_core.assert_called_once()

        mock_guidance.assert_called_once()

    # ======================================
    # PRIVACY REGRESSION TESTS
    # ======================================

    def test_26_preserve_safe_text(self):

        self.assertEqual(
            filter_output_privacy("AI Engineer"),
            "AI Engineer"
        )

    def test_27_preserve_non_sensitive_content(self):

        result = filter_output_privacy(
            "Python developer test@example.com"
        )

        self.assertIn(
            "Python developer",
            result
        )

        self.assertNotIn(
            "test@example.com",
            result
        )

    @patch("complete_analysis.analyze_resume_core")
    def test_28_reject_personal_information_in_role(
        self,
        mock_core
    ):

        with self.assertRaises(AIServiceError) as error:

            analyze_resume_completely(
                "Skills: Python",
                "AI Engineer test@example.com",
                consent=True
            )

        self.assertEqual(
            error.exception.code,
            "INVALID_TARGET_ROLE"
        )

        mock_core.assert_not_called()


# ==========================================
# RUN TESTS
# ==========================================

if __name__ == "__main__":

    unittest.main(verbosity=2)