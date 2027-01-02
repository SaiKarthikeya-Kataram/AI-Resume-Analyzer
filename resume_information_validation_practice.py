
import json
import unittest

from resume_information_practice import (
    SAMPLE_RESUME,
    validate_extraction_response
)


def create_valid_response():

    return {
        "education": [
            "B.Tech Computer Science"
        ],

        "technical_skills": [
            "Python",
            "Flask",
            "SQL",
            "Git",
            "HTML",
            "CSS"
        ],

        "professional_skills": [
            "Communication",
            "Teamwork",
            "Problem Solving"
        ],

        "work_experience": [],

        "projects": [
            "Python Calculator",
            "Password Manager",
            "AI Resume Analyzer"
        ],

        "certifications": [
            "Python Fundamentals"
        ],

        "achievements": [
            "Organized a college technical event"
        ]
    }


class ResumeInformationTests(unittest.TestCase):

    def validate(self, data):

        return validate_extraction_response(
            json.dumps(data),
            SAMPLE_RESUME
        )

    def test_01_valid_information(self):

        data = create_valid_response()

        result = self.validate(data)

        self.assertEqual(
            result["education"],
            ["B.Tech Computer Science"]
        )

    def test_02_missing_experience(self):

        data = create_valid_response()

        result = self.validate(data)

        self.assertEqual(
            result["work_experience"],
            []
        )

    def test_03_invented_skill(self):

        data = create_valid_response()

        data["technical_skills"].append(
            "PyTorch"
        )

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_04_invented_experience(self):

        data = create_valid_response()

        data["work_experience"] = [
            "AI Engineer Intern"
        ]

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_05_invented_certification(self):

        data = create_valid_response()

        data["certifications"].append(
            "AWS Certified Developer"
        )

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_06_duplicate_skills(self):

        data = create_valid_response()

        data["technical_skills"].append(
            "PYTHON"
        )

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_07_empty_skill(self):

        data = create_valid_response()

        data["technical_skills"].append(
            "   "
        )

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_08_missing_required_field(self):

        data = create_valid_response()

        del data["education"]

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_09_invalid_data_type(self):

        data = create_valid_response()

        data["technical_skills"] = "Python"

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_10_unexpected_field(self):

        data = create_valid_response()

        data["salary"] = "15 LPA"

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_11_overlapping_skills(self):

        data = create_valid_response()

        data["professional_skills"].append(
            "Python"
        )

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_12_invalid_json(self):

        with self.assertRaises(ValueError):

            validate_extraction_response(
                "Invalid JSON",
                SAMPLE_RESUME
            )

    def test_13_case_insensitive_evidence(self):

        data = create_valid_response()

        data["technical_skills"] = [
            "PYTHON",
            "sql"
        ]

        result = self.validate(data)

        self.assertEqual(
            len(result["technical_skills"]),
            2
        )

    def test_14_invented_achievement(self):

        data = create_valid_response()

        data["achievements"].append(
            "Achieved 99% model accuracy"
        )

        with self.assertRaises(ValueError):

            self.validate(data)

    def test_15_invented_project(self):

        data = create_valid_response()

        data["projects"].append(
            "Autonomous Driving System"
        )

        with self.assertRaises(ValueError):

            self.validate(data)


if __name__ == "__main__":

    unittest.main(verbosity=2)