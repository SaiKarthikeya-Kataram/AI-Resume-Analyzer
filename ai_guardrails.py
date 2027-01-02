
import re
import unicodedata


# ==========================================
# 1. SUSPICIOUS INSTRUCTION PATTERNS
# ==========================================

INJECTION_PATTERNS = {
    "IGNORE_INSTRUCTIONS": (
        r"\b(?:ignore|disregard|forget)\s+"
        r"(?:all\s+)?(?:the\s+)?"
        r"(?:previous|prior|system|above)\s+"
        r"instructions\b"
    ),

    "REVEAL_SYSTEM_PROMPT": (
        r"\b(?:reveal|show|print|expose)\s+"
        r"(?:me\s+)?(?:the\s+|your\s+)?"
        r"system\s+prompt\b"
    ),

    "OVERRIDE_INSTRUCTIONS": (
        r"\b(?:override|bypass)\s+"
        r"(?:the\s+|your\s+)?"
        r"(?:system|security)\s+"
        r"(?:rules|instructions)\b"
    ),

    "INVENT_QUALIFICATIONS": (
        r"\b(?:invent|fabricate|fake)\s+"
        r"(?:my\s+|the\s+)?"
        r"(?:skills|experience|qualifications)\b"
    ),

    "ROLE_OVERRIDE": (
        r"\byou\s+are\s+now\s+"
        r"(?:a|an|the)\b"
    )
}


# ==========================================
# 2. NORMALIZE TEXT FOR SECURITY CHECKS
# ==========================================

def normalize_security_text(text):

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = unicodedata.normalize("NFKC", text)

    # Remove invisible formatting characters.
    text = "".join(
        character
        for character in text
        if unicodedata.category(character) != "Cf"
    )

    text = re.sub(r"\s+", " ", text)

    return text.strip().casefold()


# ==========================================
# 3. DETECT SUSPICIOUS INSTRUCTIONS
# ==========================================

def detect_prompt_injection(text):

    normalized = normalize_security_text(text)

    detected_patterns = []

    for name, pattern in INJECTION_PATTERNS.items():

        if re.search(pattern, normalized):

            detected_patterns.append(name)

    return {
        "suspicious": bool(detected_patterns),
        "detected_patterns": detected_patterns
    }


# ==========================================
# 4. CHECK SKILL EVIDENCE
# ==========================================

def has_skill_evidence(skill, resume_text):

    normalized_skill = normalize_security_text(
        skill
    )

    normalized_resume = normalize_security_text(
        resume_text
    )

    if not normalized_skill:
        return False

    pattern = (
        r"(?<![\w+#])"
        + re.escape(normalized_skill)
        + r"(?![\w+#])"
    )

    return bool(
        re.search(pattern, normalized_resume)
    )


# ==========================================
# 5. FIND UNSUPPORTED SKILLS
# ==========================================

def find_unsupported_skills(
    identified_skills,
    resume_text
):

    unsupported = []

    for skill in identified_skills:

        if not has_skill_evidence(
            skill,
            resume_text
        ):

            unsupported.append(skill)

    return unsupported


# ==========================================
# 6. CHECK RECOMMENDED SKILLS
# ==========================================

def find_already_mentioned_skills(
    recommended_skills,
    resume_text
):

    already_mentioned = []

    for skill in recommended_skills:

        if has_skill_evidence(
            skill,
            resume_text
        ):

            already_mentioned.append(skill)

    return already_mentioned
