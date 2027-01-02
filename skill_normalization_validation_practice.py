import unittest

from skill_normalization_practice import (
    normalize_skill,
    normalize_skill_list,
    categorize_skill,
    categorize_skills,
    compare_normalized_skills
)


class SkillNormalizationTests(unittest.TestCase):

    def test_01_case_normalization(self):

        self.assertEqual(
            normalize_skill("PYTHON"),
            "Python"
        )

    def test_02_whitespace_normalization(self):

        self.assertEqual(
            normalize_skill("  Machine   Learning  "),
            "Machine Learning"
        )

    def test_03_ml_alias(self):

        self.assertEqual(
            normalize_skill("ML"),
            "Machine Learning"
        )

    def test_04_nlp_alias(self):

        self.assertEqual(
            normalize_skill("NLP"),
            "Natural Language Processing"
        )

    def test_05_javascript_alias(self):

        self.assertEqual(
            normalize_skill("JS"),
            "JavaScript"
        )

    def test_06_postgresql_alias(self):

        self.assertEqual(
            normalize_skill("Postgres"),
            "PostgreSQL"
        )

    def test_07_kubernetes_alias(self):

        self.assertEqual(
            normalize_skill("K8s"),
            "Kubernetes"
        )

    def test_08_professional_skill_alias(self):

        self.assertEqual(
            normalize_skill("Team Work"),
            "Teamwork"
        )

    def test_09_duplicate_removal(self):

        result = normalize_skill_list([
            "Python",
            "PYTHON",
            "python"
        ])

        self.assertEqual(
            result,
            ["Python"]
        )

    def test_10_alias_duplicate_removal(self):

        result = normalize_skill_list([
            "ML",
            "Machine Learning",
            "ml"
        ])

        self.assertEqual(
            result,
            ["Machine Learning"]
        )

    def test_11_unknown_skill_preserved(self):

        self.assertEqual(
            normalize_skill("Apache Airflow"),
            "Apache Airflow"
        )

    def test_12_unknown_skill_category(self):

        self.assertEqual(
            categorize_skill("Apache Airflow"),
            "Other"
        )

    def test_13_programming_category(self):

        self.assertEqual(
            categorize_skill("Python"),
            "Programming Languages"
        )

    def test_14_ai_category(self):

        self.assertEqual(
            categorize_skill("ML"),
            "AI and Machine Learning"
        )

    def test_15_professional_category(self):

        self.assertEqual(
            categorize_skill("Team Work"),
            "Professional Skills"
        )

    def test_16_grouped_categories(self):

        result = categorize_skills([
            "Python",
            "Java",
            "ML",
            "Communication"
        ])

        self.assertEqual(
            result["Programming Languages"],
            ["Python", "Java"]
        )

        self.assertEqual(
            result["AI and Machine Learning"],
            ["Machine Learning"]
        )

    def test_17_normalized_matching(self):

        result = compare_normalized_skills(
            ["ML", "JS"],
            ["Machine Learning", "JavaScript"]
        )

        self.assertEqual(
            result["match_score"],
            100.0
        )

    def test_18_missing_skill_detection(self):

        result = compare_normalized_skills(
            ["ML", "Python"],
            ["Machine Learning", "Python", "Docker"]
        )

        self.assertEqual(
            result["missing_skills"],
            ["Docker"]
        )

        self.assertEqual(
            result["match_score"],
            66.67
        )

    def test_19_empty_required_skills(self):

        with self.assertRaises(ValueError):

            compare_normalized_skills(
                ["Python"],
                []
            )

    def test_20_distinct_skills_preserved(self):

        result = normalize_skill_list([
            "Java",
            "JavaScript",
            "C",
            "C++",
            "C#",
            "Git",
            "GitHub"
        ])

        self.assertEqual(
            len(result),
            7
        )

    def test_21_invalid_skill_type(self):

        with self.assertRaises(ValueError):

            normalize_skill(123)

    def test_22_empty_skill(self):

        with self.assertRaises(ValueError):

            normalize_skill("   ")

    def test_23_unknown_skill_matching(self):

        result = compare_normalized_skills(
            ["Apache Airflow"],
            ["apache airflow"]
        )

        self.assertEqual(
            result["match_score"],
            100.0
        )

    def test_24_duplicate_requirements(self):

        result = compare_normalized_skills(
            ["Python"],
            ["Python", "PYTHON", "Docker"]
        )

        self.assertEqual(
            result["match_score"],
            50.0
        )

    def test_25_invalid_skill_list(self):

        with self.assertRaises(ValueError):

            normalize_skill_list("Python")


if __name__ == "__main__":

    unittest.main(verbosity=2)