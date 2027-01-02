import unittest

from skill_classification_practice import (
    SAMPLE_RESUME,
    find_skill_evidence,
    classify_skill,
    classify_resume_skills
)


class SkillClassificationTests(unittest.TestCase):

    def test_01_technical_skill(self):

        result = classify_skill(
            "Python",
            SAMPLE_RESUME,
            "technical"
        )

        self.assertEqual(
            result["status"],
            "mentioned"
        )

    def test_02_professional_skill(self):

        result = classify_skill(
            "Communication",
            SAMPLE_RESUME,
            "professional"
        )

        self.assertEqual(
            result["status"],
            "mentioned"
        )

    def test_03_missing_skill(self):

        result = classify_skill(
            "NumPy",
            SAMPLE_RESUME,
            "technical"
        )

        self.assertEqual(
            result["status"],
            "not_found"
        )

    def test_04_learning_objective(self):

        result = classify_skill(
            "PyTorch",
            SAMPLE_RESUME,
            "technical"
        )

        self.assertEqual(
            result["status"],
            "needs_review"
        )

    def test_05_negative_statement(self):

        result = classify_skill(
            "TensorFlow",
            SAMPLE_RESUME,
            "technical"
        )

        self.assertEqual(
            result["status"],
            "needs_review"
        )

    def test_06_case_insensitive(self):

        self.assertTrue(
            find_skill_evidence(
                "PYTHON",
                SAMPLE_RESUME
            )
        )

    def test_07_partial_word(self):

        self.assertEqual(
            find_skill_evidence(
                "Java",
                "Skills: JavaScript"
            ),
            []
        )

    def test_08_cpp_skill(self):

        self.assertTrue(
            find_skill_evidence(
                "C++",
                "Skills: C++ and Python"
            )
        )

    def test_09_csharp_skill(self):

        self.assertTrue(
            find_skill_evidence(
                "C#",
                "Skills: C# and SQL"
            )
        )

    def test_10_duplicate_skills(self):

        result = classify_resume_skills(
            SAMPLE_RESUME,
            ["Python", "PYTHON", " python "],
            []
        )

        self.assertEqual(
            result["summary"]["total_skills"],
            1
        )

    def test_11_empty_resume(self):

        with self.assertRaises(ValueError):

            classify_resume_skills(
                "",
                ["Python"],
                []
            )

    def test_12_empty_skill(self):

        with self.assertRaises(ValueError):

            find_skill_evidence(
                " ",
                SAMPLE_RESUME
            )

    def test_13_multiple_evidence_lines(self):

        evidence = find_skill_evidence(
            "Flask",
            SAMPLE_RESUME
        )

        self.assertEqual(
            len(evidence),
            2
        )

    def test_14_ambiguous_evidence(self):

        result = classify_skill(
            "Python",
            "Skills: Python\n"
            "No experience with Python",
            "technical"
        )

        self.assertEqual(
            result["status"],
            "needs_review"
        )

    def test_15_classification_summary(self):

        result = classify_resume_skills(
            SAMPLE_RESUME,
            [
                "Python",
                "PyTorch",
                "TensorFlow",
                "NumPy"
            ],
            [
                "Communication",
                "Leadership"
            ]
        )

        self.assertEqual(
            result["summary"],
            {
                "total_skills": 6,
                "mentioned": 2,
                "needs_review": 2,
                "not_found": 2
            }
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)