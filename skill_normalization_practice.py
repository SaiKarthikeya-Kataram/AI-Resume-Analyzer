import unicodedata


# ==========================================
# 1. SKILL ALIAS MAPPING
# ==========================================

SKILL_ALIASES = {
    "ml": "Machine Learning",
    "dl": "Deep Learning",
    "ai": "Artificial Intelligence",
    "nlp": "Natural Language Processing",
    "cv": "Computer Vision",

    "js": "JavaScript",
    "ts": "TypeScript",

    "react.js": "React",
    "reactjs": "React",

    "nodejs": "Node.js",
    "node.js": "Node.js",

    "vuejs": "Vue.js",
    "vue.js": "Vue.js",

    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",

    "sklearn": "Scikit-learn",
    "scikit learn": "Scikit-learn",

    "tf": "TensorFlow",
    "k8s": "Kubernetes",

    "amazon web services": "AWS",
    "google cloud platform": "GCP",

    "rest api": "REST APIs",
    "restful api": "REST APIs",
    "restful apis": "REST APIs",

    "oop": "Object-Oriented Programming",
    "oops": "Object-Oriented Programming",

    "dsa": "Data Structures and Algorithms",

    "team work": "Teamwork",
    "problem-solving": "Problem Solving",
    "time-management": "Time Management"
}

SKILL_ALIASES.update({
    "python programming": "Python",
    "python programming language": "Python",
    "version control (git)": "Git",
    "git version control": "Git",
    "version control using git": "Git",
    "machine learning fundamentals": "Machine Learning",
    "machine learning basics": "Machine Learning",
    "deep learning fundamentals": "Deep Learning",
    "basic statistics": "Statistics",
    "statistics fundamentals": "Statistics",
    "sql programming": "SQL",
    "java programming": "Java",
    "javascript programming": "JavaScript",
    "c++ programming": "C++",
    "docker containers": "Docker",
    "kubernetes orchestration": "Kubernetes"
})
# ==========================================
# 2. SKILL CATEGORY MAPPING
# ==========================================

SKILL_CATEGORIES = {
    "Programming Languages": [
        "Python",
        "Java",
        "JavaScript",
        "TypeScript",
        "C",
        "C++",
        "C#",
        "Go",
        "Rust",
        "Kotlin",
        "Swift"
    ],

    "AI and Machine Learning": [
        "Artificial Intelligence",
        "Machine Learning",
        "Deep Learning",
        "Natural Language Processing",
        "Computer Vision",
        "TensorFlow",
        "PyTorch",
        "Scikit-learn",
        "Model Evaluation",
        "Generative AI",
        "Prompt Engineering"
    ],

    "Web Development": [
        "HTML",
        "CSS",
        "Flask",
        "Django",
        "FastAPI",
        "React",
        "Node.js",
        "Vue.js",
        "Angular",
        "REST APIs"
    ],

    "Databases": [
        "SQL",
        "MySQL",
        "PostgreSQL",
        "MongoDB",
        "SQLite",
        "TiDB",
        "SQLAlchemy",
        "Redis"
    ],

    "Cloud and DevOps": [
        "AWS",
        "Azure",
        "GCP",
        "Docker",
        "Kubernetes",
        "Jenkins",
        "Terraform",
        "CI/CD",
        "Linux"
    ],

    "Data Analysis": [
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Seaborn",
        "Excel",
        "Power BI",
        "Tableau",
        "Statistics"
    ],

    "Version Control": [
        "Git",
        "GitHub",
        "GitLab",
        "Bitbucket"
    ],

    "Cybersecurity": [
        "Network Security",
        "Penetration Testing",
        "Cryptography",
        "Security Auditing"
    ],

    "Software Testing": [
        "Pytest",
        "Unittest",
        "Selenium",
        "Unit Testing",
        "Integration Testing"
    ],

    "Computer Science Fundamentals": [
        "Object-Oriented Programming",
        "Data Structures and Algorithms",
        "Operating Systems",
        "Computer Networks"
    ],

    "Professional Skills": [
        "Communication",
        "Teamwork",
        "Problem Solving",
        "Leadership",
        "Time Management",
        "Adaptability",
        "Critical Thinking"
    ]
}


# ==========================================
# 3. NORMALIZE TEXT
# ==========================================

def normalize_key(text):

    if not isinstance(text, str):

        raise ValueError(
            "Skill must be a string."
        )

    text = unicodedata.normalize(
        "NFC",
        text
    )

    text = text.casefold()

    return " ".join(text.split())


# ==========================================
# 4. BUILD SKILL LOOKUP TABLES
# ==========================================

CANONICAL_SKILLS = {}

CATEGORY_LOOKUP = {}

for category, skills in SKILL_CATEGORIES.items():

    for skill in skills:

        key = normalize_key(skill)

        CANONICAL_SKILLS[key] = skill

        CATEGORY_LOOKUP[key] = category


# ==========================================
# 5. NORMALIZE INDIVIDUAL SKILL
# ==========================================

def normalize_skill(skill):

    key = normalize_key(skill)

    if not key:

        raise ValueError(
            "Skill cannot be empty."
        )

    # Check known aliases.

    if key in SKILL_ALIASES:

        return SKILL_ALIASES[key]

    # Check known canonical skill names.

    if key in CANONICAL_SKILLS:

        return CANONICAL_SKILLS[key]

    # Preserve unfamiliar skill names.

    return " ".join(skill.split())


# ==========================================
# 6. NORMALIZE AND REMOVE DUPLICATES
# ==========================================

def normalize_skill_list(skills):

    if not isinstance(skills, list):

        raise ValueError(
            "Skills must be provided as a list."
        )

    normalized_skills = []

    seen = set()

    for skill in skills:

        key = normalize_key(skill)

        if not key:

            continue

        canonical = normalize_skill(skill)

        canonical_key = normalize_key(
            canonical
        )

        if canonical_key in seen:

            continue

        seen.add(canonical_key)

        normalized_skills.append(canonical)

    return normalized_skills


# ==========================================
# 7. IDENTIFY SKILL CATEGORY
# ==========================================

def categorize_skill(skill):

    canonical = normalize_skill(skill)

    key = normalize_key(canonical)

    return CATEGORY_LOOKUP.get(
        key,
        "Other"
    )


# ==========================================
# 8. GROUP SKILLS BY CATEGORY
# ==========================================

def categorize_skills(skills):

    normalized_skills = normalize_skill_list(
        skills
    )

    categories = {}

    for skill in normalized_skills:

        category = categorize_skill(skill)

        if category not in categories:

            categories[category] = []

        categories[category].append(skill)

    return categories


# ==========================================
# 9. COMPARE NORMALIZED SKILLS
# ==========================================

def compare_normalized_skills(
    resume_skills,
    required_skills
):

    resume = normalize_skill_list(
        resume_skills
    )

    required = normalize_skill_list(
        required_skills
    )

    if not required:

        raise ValueError(
            "Required skills cannot be empty."
        )

    resume_keys = {
        normalize_key(skill)
        for skill in resume
    }

    matched = []

    missing = []

    for skill in required:

        if normalize_key(skill) in resume_keys:

            matched.append(skill)

        else:

            missing.append(skill)

    score = round(
        len(matched) / len(required) * 100,
        2
    )

    return {
        "normalized_resume_skills": resume,

        "normalized_required_skills": required,

        "matched_skills": matched,

        "missing_skills": missing,

        "match_score": score
    }


# ==========================================
# 10. MAIN PRACTICE PROGRAM
# ==========================================

def main():

    resume_skills = [
        "python",
        "PYTHON",
        "ML",
        "Machine Learning",
        "NLP",
        "JS",
        "JavaScript",
        "React.js",
        "Postgres",
        "SQL",
        "Git",
        "K8s",
        "Team Work",
        "Communication",
        "Apache Airflow"
    ]

    required_skills = [
        "Python",
        "Machine Learning",
        "Natural Language Processing",
        "JavaScript",
        "React",
        "PostgreSQL",
        "SQL",
        "Git",
        "Kubernetes",
        "Teamwork",
        "Communication",
        "PyTorch",
        "Docker"
    ]

    normalized = normalize_skill_list(
        resume_skills
    )

    categories = categorize_skills(
        resume_skills
    )

    comparison = compare_normalized_skills(
        resume_skills,
        required_skills
    )

    print("=" * 60)
    print("RESUMEAI - SKILL NORMALIZATION")
    print("=" * 60)

    print("\nOriginal Skills:")

    for skill in resume_skills:

        print(f"  - {skill}")

    print("\nNormalized Skills:")

    for skill in normalized:

        print(f"  - {skill}")

    print("\nNormalization Summary:")

    print(
        f"Original Skill Entries: "
        f"{len(resume_skills)}"
    )

    print(
        f"Unique Normalized Skills: "
        f"{len(normalized)}"
    )

    print(
        f"Duplicate Entries Removed: "
        f"{len(resume_skills) - len(normalized)}"
    )

    print("\n" + "=" * 60)
    print("SKILL CATEGORIES")
    print("=" * 60)

    for category, skills in categories.items():

        print(f"\n{category}:")

        for skill in skills:

            print(f"  - {skill}")

    print("\n" + "=" * 60)
    print("NORMALIZED SKILL MATCHING")
    print("=" * 60)

    print(
        f"\nRequired Skills: "
        f"{len(comparison['normalized_required_skills'])}"
    )

    print(
        f"Matched Skills: "
        f"{len(comparison['matched_skills'])}"
    )

    print(
        f"Missing Skills: "
        f"{len(comparison['missing_skills'])}"
    )

    print(
        f"Match Score: "
        f"{comparison['match_score']:.2f}%"
    )

    print("\nSkills Not Found:")

    for skill in comparison["missing_skills"]:

        print(f"  - {skill}")

    print("\nAdditional AI Requests: 0")
    print("AI API Charges: INR 0")

    print(
        "\nNote: This score measures skill coverage,"
        " not verified proficiency."
    )

    print("=" * 60)


if __name__ == "__main__":
    main()