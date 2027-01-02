def normalize_skills(skills):
    return {
        skill.strip().casefold()
        for skill in skills
        if skill.strip()
    }


def analyze_skill_match(resume_skills, required_skills):

    resume = normalize_skills(resume_skills)
    required = normalize_skills(required_skills)

    if not required:
        raise ValueError(
            "At least one required skill is needed."
        )

    matched_skills = resume & required
    missing_skills = required - resume
    additional_skills = resume - required

    match_score = round(
        (len(matched_skills) / len(required)) * 100,
        2
    )

    return {
        "total_required_skills": len(required),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "additional_skills": sorted(additional_skills),
        "match_score": match_score
    }


def main():

    target_role = "AI Engineer"

    resume_skills = [
        "Python",
        "SQL",
        "Git",
        "Flask",
        "HTML",
        "CSS"
    ]

    required_skills = [
        "Python",
        "SQL",
        "Git",
        "Machine Learning",
        "PyTorch",
        "NumPy"
    ]

    results = analyze_skill_match(
        resume_skills,
        required_skills
    )

    print("=" * 55)
    print("RESUMEAI - BASIC RESUME MATCHING")
    print("=" * 55)

    print(f"\nTarget Role: {target_role}")

    print(
        f"Required Skills: "
        f"{results['total_required_skills']}"
    )

    print(
        f"Matched Skills: "
        f"{len(results['matched_skills'])}"
    )

    print(
        f"Missing Skills: "
        f"{len(results['missing_skills'])}"
    )

    print(
        f"\nResume Skill Match: "
        f"{results['match_score']:.2f}%"
    )

    print("\nMatched Skills:")

    for skill in results["matched_skills"]:
        print(f"  - {skill}")

    print("\nRecommended Learning Areas:")

    for skill in results["missing_skills"]:
        print(f"  - {skill}")

    print("\nAdditional Resume Skills:")

    for skill in results["additional_skills"]:
        print(f"  - {skill}")

    print("\nNote: This is an estimated skill coverage score.")
    print("It is not an official ATS or hiring score.")

    print("=" * 55)


if __name__ == "__main__":
    main()