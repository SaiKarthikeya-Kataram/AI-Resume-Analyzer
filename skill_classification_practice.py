import re
import unicodedata


# ==========================================
# 1. SYNTHETIC SAMPLE RESUME
# ==========================================

SAMPLE_RESUME = """
Education:
B.Tech Computer Science

Technical Skills:
Python, Flask, SQL, Git, HTML, CSS

Professional Skills:
Communication, Teamwork, Problem Solving

Projects:
Developed a web application using Flask.

Career Objective:
Interested in learning PyTorch.

Additional Information:
No experience with TensorFlow.
"""


# ==========================================
# 2. NORMALIZE TEXT
# ==========================================

def normalize_text(text):

    text = unicodedata.normalize("NFC", text)

    text = text.casefold()

    return " ".join(text.split())


# ==========================================
# 3. FIND SKILL EVIDENCE
# ==========================================

def find_skill_evidence(skill, resume_text):

    normalized_skill = normalize_text(skill)

    if not normalized_skill:

        raise ValueError("Skill cannot be empty.")

    pattern = (
        r"(?<![\w+#])"
        + re.escape(normalized_skill)
        + r"(?![\w+#])"
    )

    evidence = []

    for line in resume_text.splitlines():

        normalized_line = normalize_text(line)

        if re.search(pattern, normalized_line):

            evidence.append(line.strip())

    return evidence


# ==========================================
# 4. IDENTIFY AMBIGUOUS CONTEXT
# ==========================================

REVIEW_PHRASES = [
    "interested in learning",
    "want to learn",
    "planning to learn",
    "currently learning",
    "no experience",
    "no knowledge",
    "not familiar",
    "not experienced",
    "never used"
]


def needs_context_review(evidence):

    normalized = normalize_text(evidence)

    return any(
        phrase in normalized
        for phrase in REVIEW_PHRASES
    )


# ==========================================
# 5. CLASSIFY SKILL EVIDENCE
# ==========================================

def classify_skill(skill, resume_text, category):

    evidence = find_skill_evidence(
        skill,
        resume_text
    )

    if not evidence:

        status = "not_found"

    elif any(
        needs_context_review(line)
        for line in evidence
    ):

        status = "needs_review"

    else:

        status = "mentioned"

    return {
        "skill": skill.strip(),
        "category": category,
        "status": status,
        "evidence": evidence
    }


# ==========================================
# 6. CLASSIFY ALL SKILLS
# ==========================================

def classify_resume_skills(
    resume_text,
    technical_skills,
    professional_skills
):

    if not isinstance(resume_text, str):

        raise ValueError(
            "Resume text must be a string."
        )

    if not resume_text.strip():

        raise ValueError(
            "Resume text cannot be empty."
        )

    results = {
        "technical_skills": [],
        "professional_skills": []
    }

    categories = [
        (
            "technical",
            technical_skills,
            "technical_skills"
        ),
        (
            "professional",
            professional_skills,
            "professional_skills"
        )
    ]

    for category, skills, key in categories:

        seen = set()

        for skill in skills:

            normalized = normalize_text(skill)

            if not normalized:

                continue

            if normalized in seen:

                continue

            seen.add(normalized)

            result = classify_skill(
                skill,
                resume_text,
                category
            )

            results[key].append(result)

    all_skills = (
        results["technical_skills"]
        + results["professional_skills"]
    )

    results["summary"] = {
        "total_skills": len(all_skills),

        "mentioned": sum(
            skill["status"] == "mentioned"
            for skill in all_skills
        ),

        "needs_review": sum(
            skill["status"] == "needs_review"
            for skill in all_skills
        ),

        "not_found": sum(
            skill["status"] == "not_found"
            for skill in all_skills
        )
    }

    return results


# ==========================================
# 7. DISPLAY CLASSIFICATION
# ==========================================

def display_results(results):

    print("\n" + "=" * 60)
    print("RESUMEAI - SKILL CLASSIFICATION")
    print("=" * 60)

    categories = {
        "Technical Skills": "technical_skills",
        "Professional Skills": "professional_skills"
    }

    for title, key in categories.items():

        print(f"\n{title}:")
        print("-" * 60)

        for item in results[key]:

            print(f"\nSkill: {item['skill']}")

            print(
                f"Status: {item['status'].upper()}"
            )

            for evidence in item["evidence"]:

                print(f"Evidence: {evidence}")

    print("\n" + "=" * 60)
    print("CLASSIFICATION SUMMARY")
    print("=" * 60)

    summary = results["summary"]

    print(
        f"Total Skills: "
        f"{summary['total_skills']}"
    )

    print(
        f"Mentioned: "
        f"{summary['mentioned']}"
    )

    print(
        f"Needs Review: "
        f"{summary['needs_review']}"
    )

    print(
        f"Not Found: "
        f"{summary['not_found']}"
    )

    print("\nAdditional AI Requests: 0")
    print("AI API Charges: INR 0")

    print(
        "\nNote: Text evidence does not prove "
        "actual skill proficiency."
    )

    print("=" * 60)


# ==========================================
# 8. MAIN PRACTICE PROGRAM
# ==========================================

def main():

    technical_skills = [
        "Python",
        "Flask",
        "SQL",
        "Git",
        "HTML",
        "CSS",
        "PyTorch",
        "TensorFlow",
        "NumPy"
    ]

    professional_skills = [
        "Communication",
        "Teamwork",
        "Problem Solving",
        "Leadership"
    ]

    results = classify_resume_skills(
        SAMPLE_RESUME,
        technical_skills,
        professional_skills
    )

    display_results(results)


if __name__ == "__main__":
    main()