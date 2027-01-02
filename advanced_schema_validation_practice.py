import unittest

from pydantic import ValidationError

from analysis_schemas import (
    CompleteResumeAnalysis,
    MatchScore,
    SkillAssessment
)

from advanced_schema_practice import (
    create_sample_analysis
)


class AdvancedSchemaTests(unittest.TestCase):

    def setUp(self):

        self.data = create_sample_analysis()

    def validate(self):

        return CompleteResumeAnalysis.model_validate(
            self.data
        )

    def test_01_valid_complete_analysis(self):

        result = self.validate()

        self.assertEqual(
            result.target_role,
            "AI Engineer"
        )

    def test_02_valid_match_score(self):

        self.assertEqual(
            self.validate().match_score.score,
            50.0
        )

    def test_03_score_above_100(self):

        self.data["match_score"]["score"] = 110.0

        with self.assertRaises(ValidationError):

            self.validate()

    def test_04_negative_score(self):

        self.data["match_score"]["score"] = -10.0

        with self.assertRaises(ValidationError):

            self.validate()

    def test_05_incorrect_score_calculation(self):

        self.data["match_score"]["score"] = 90.0

        with self.assertRaises(ValidationError):

            self.validate()

    def test_06_inconsistent_skill_counts(self):

        self.data["match_score"]["matched"] = 3

        with self.assertRaises(ValidationError):

            self.validate()

    def test_07_invalid_priority(self):

        self.data["role_requirements"][
            "requirements"
        ][0]["priority"] = "urgent"

        with self.assertRaises(ValidationError):

            self.validate()

    def test_08_invalid_difficulty(self):

        self.data["project_recommendations"][
            0
        ]["difficulty"] = "expert"

        with self.assertRaises(ValidationError):

            self.validate()

    def test_09_invalid_interview_category(self):

        self.data["interview_questions"][
            0
        ]["category"] = "unknown"

        with self.assertRaises(ValidationError):

            self.validate()

    def test_10_missing_required_field(self):

        del self.data["resume_profile"]

        with self.assertRaises(ValidationError):

            self.validate()

    def test_11_unexpected_field(self):

        self.data["guaranteed_salary"] = 1500000

        with self.assertRaises(ValidationError):

            self.validate()

    def test_12_invalid_data_type(self):

        self.data["match_score"]["matched"] = "2"

        with self.assertRaises(ValidationError):

            self.validate()

    def test_13_mismatched_target_role(self):

        self.data["role_requirements"][
            "target_role"
        ] = "Data Analyst"

        with self.assertRaises(ValidationError):

            self.validate()

    def test_14_duplicate_requirements(self):

        requirements = self.data[
            "role_requirements"
        ]["requirements"]

        requirements.append(
            requirements[0].copy()
        )

        with self.assertRaises(ValidationError):

            self.validate()

    def test_15_duplicate_assessments(self):

        assessments = self.data[
            "skill_gap_analysis"
        ]["assessments"]

        assessments.append(
            assessments[0].copy()
        )

        with self.assertRaises(ValidationError):

            self.validate()

    def test_16_missing_skill_assessment(self):

        self.data["skill_gap_analysis"][
            "assessments"
        ].pop()

        with self.assertRaises(ValidationError):

            self.validate()

    def test_17_inconsistent_priority(self):

        self.data["skill_gap_analysis"][
            "assessments"
        ][0]["priority"] = "low"

        with self.assertRaises(ValidationError):

            self.validate()

    def test_18_inconsistent_category(self):

        self.data["skill_gap_analysis"][
            "assessments"
        ][0]["category"] = "Other"

        with self.assertRaises(ValidationError):

            self.validate()

    def test_19_invalid_evidence_status(self):

        self.data["skill_gap_analysis"][
            "assessments"
        ][0]["status"] = "expert"

        with self.assertRaises(ValidationError):

            self.validate()

    def test_20_mentioned_without_evidence(self):

        self.data["skill_gap_analysis"][
            "assessments"
        ][0]["evidence"] = []

        with self.assertRaises(ValidationError):

            self.validate()

    def test_21_missing_skill_with_evidence(self):

        self.data["skill_gap_analysis"][
            "assessments"
        ][1]["evidence"] = [
            "Machine Learning"
        ]

        with self.assertRaises(ValidationError):

            self.validate()

    def test_22_invalid_roadmap_duration(self):

        self.data["career_roadmap"][
            "stages"
        ][0]["duration_weeks"] = 0

        with self.assertRaises(ValidationError):

            self.validate()

    def test_23_invalid_roadmap_order(self):

        self.data["career_roadmap"][
            "stages"
        ][1]["stage_number"] = 1

        with self.assertRaises(ValidationError):

            self.validate()

    def test_24_empty_project_title(self):

        self.data["project_recommendations"][
            0
        ]["title"] = ""

        with self.assertRaises(ValidationError):

            self.validate()

    def test_25_json_schema_generation(self):

        schema = (
            CompleteResumeAnalysis.model_json_schema()
        )

        self.assertIn(
            "match_score",
            schema["properties"]
        )

        self.assertIn("$defs", schema)

    def test_26_json_round_trip(self):

        analysis = self.validate()

        json_text = analysis.model_dump_json()

        restored = (
            CompleteResumeAnalysis.model_validate_json(
                json_text
            )
        )

        self.assertEqual(
            restored.model_dump(),
            analysis.model_dump()
        )

    def test_27_empty_optional_information(self):

        result = self.validate()

        self.assertEqual(
            result.resume_profile.work_experience,
            []
        )

    def test_28_review_skill_score(self):

        result = MatchScore(
            total_required=4,
            matched=2,
            missing=1,
            needs_review=1,
            score=50.0
        )

        self.assertEqual(
            result.score,
            50.0
        )

    def test_29_review_skill_evidence(self):

        result = SkillAssessment(
            skill="PyTorch",
            category="AI and Machine Learning",
            priority="medium",
            status="needs_review",
            evidence=[
                "Interested in learning PyTorch."
            ]
        )

        self.assertEqual(
            result.status,
            "needs_review"
        )

    def test_30_cross_module_score_consistency(self):

        self.data["match_score"] = {
            "total_required": 4,
            "matched": 3,
            "missing": 1,
            "needs_review": 0,
            "score": 75.0
        }

        with self.assertRaises(ValidationError):

            self.validate()


if __name__ == "__main__":

    unittest.main(verbosity=2)