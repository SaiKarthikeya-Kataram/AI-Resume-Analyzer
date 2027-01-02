import time

from pydantic import ValidationError

from analysis_engine import analyze_resume_core
from career_engine import generate_career_guidance
from analysis_schemas import CompleteResumeAnalysis

from ai_service import (
    AIServiceError,
    validate_ai_input,
    validate_input_security,
    OLLAMA_MODEL
)

from resume_privacy import (
    validate_consent,
    redact_personal_information
)


# ==========================================
# 1. RECURSIVE OUTPUT PRIVACY FILTER
# ==========================================

def filter_output_privacy(value):

    if isinstance(value, str):

        redacted = redact_personal_information(value)

        return redacted["text"]

    if isinstance(value, list):

        return [
            filter_output_privacy(item)
            for item in value
        ]

    if isinstance(value, dict):

        return {
            key: filter_output_privacy(item)
            for key, item in value.items()
        }

    return value


# ==========================================
# 2. COMPLETE ANALYSIS VALIDATION
# ==========================================

def validate_complete_analysis(analysis):

    try:

        validated = CompleteResumeAnalysis.model_validate(
            analysis
        )

    except ValidationError:

        raise AIServiceError(
            "The complete analysis failed validation.",
            code="INVALID_COMPLETE_ANALYSIS",
            status_code=502
        ) from None

    return validated.model_dump()


# ==========================================
# 3. COMBINE ANALYSIS AND CAREER GUIDANCE
# ==========================================

def combine_analysis(core, guidance):

    if core["target_role"] != guidance["target_role"]:

        raise AIServiceError(
            "Analysis target roles do not match.",
            code="ROLE_MISMATCH",
            status_code=502
        )

    analysis = {
        "target_role": core["target_role"],

        "resume_profile": core["resume_profile"],

        "role_requirements": core["role_requirements"],

        "skill_gap_analysis": core["skill_gap_analysis"],

        "match_score": core["match_score"],

        "feedback": core["feedback"],

        "career_roadmap": guidance["career_roadmap"],

        "project_recommendations": (
            guidance["project_recommendations"]
        ),

        "interview_questions": (
            guidance["interview_questions"]
        ),

        "resume_improvements": (
            guidance["resume_improvements"]
        ),

        "career_recommendations": (
            guidance["career_recommendations"]
        )
    }

    return validate_complete_analysis(analysis)


# ==========================================
# 4. BACKWARD COMPATIBILITY
# ==========================================

def create_legacy_analysis(analysis):

    profile = analysis["resume_profile"]

    assessments = analysis[
        "skill_gap_analysis"
    ]["assessments"]

    recommendations = analysis[
        "career_recommendations"
    ]

    priority_order = {
        "high": 0,
        "medium": 1,
        "low": 2
    }

    missing = sorted(
        [
            item for item in assessments
            if item["status"] == "not_found"
        ],
        key=lambda item: priority_order[
            item["priority"]
        ]
    )

    recommendation = (
        recommendations[0]["recommendation"]
        if recommendations
        else "Review your documented skills and learning priorities."
    )

    return {
        "target_role": analysis["target_role"],

        "identified_skills": list(
            dict.fromkeys(
                profile["technical_skills"]
                + profile["professional_skills"]
            )
        ),

        "skill_gaps": [
            item["skill"]
            for item in missing[:3]
        ],

        "career_recommendation": recommendation
    }


# ==========================================
# 5. PERFORMANCE METADATA
# ==========================================

def build_metadata(
    core,
    guidance,
    start,
    redactions
):

    tasks = (
        core["metadata"]["ai_tasks"]
        + guidance["metadata"]["ai_tasks"]
    )

    input_tokens = sum(
        task.get("input_tokens") or 0
        for task in tasks
    )

    output_tokens = sum(
        task.get("output_tokens") or 0
        for task in tasks
    )

    elapsed = round(
        time.perf_counter() - start,
        2
    )

    output_speed = round(
        output_tokens / elapsed,
        2
    ) if elapsed > 0 else 0.0

    return {
        "provider": "ollama",
        "model": OLLAMA_MODEL,

        "local_inference": True,
        "api_cost": 0,

        "response_time": elapsed,

        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,

        "tokens_per_second": output_speed,
        "output_tokens_per_second": output_speed,

        "total_ai_tasks": len(tasks),

        "attempts": sum(
            task.get("attempts", 1)
            for task in tasks
        ),

        "retries": sum(
            task.get("retries", 0)
            for task in tasks
        ),

        "ai_tasks": tasks,

        "security": {
            "input_pattern_check_passed": True,
            "skill_evidence_check_passed": True,
            "complete_schema_validation_passed": True
        },

        "privacy": {
            "consent_provided": True,
            "privacy_filter_applied": True,
            "output_privacy_filter_applied": True,
            "resume_redactions": redactions,
            "external_ai_provider_used": False
        }
    }


# ==========================================
# 6. MAIN COMPLETE ANALYSIS FUNCTION
# ==========================================

def analyze_resume_completely(
    resume_text,
    target_role,
    consent=False
):

    start = time.perf_counter()

    # 1. Verify consent.

    validate_consent(consent)

    # 2. Validate input.

    resume_text, target_role = validate_ai_input(
        resume_text,
        target_role
    )

    # 3. Screen suspicious input.

    validate_input_security(
        resume_text,
        target_role
    )

    # 4. Filter resume personal information.

    resume_privacy_result = (
        redact_personal_information(resume_text)
    )

    safe_resume = resume_privacy_result["text"]

    redactions = resume_privacy_result["metadata"]

    # 5. Validate target role privacy.

    role_privacy_result = (
        redact_personal_information(target_role)
    )

    safe_role = role_privacy_result["text"]

    role_redactions = role_privacy_result["metadata"]

    if (
        safe_role.strip() != target_role.strip()
        or role_redactions["total_redactions"] > 0
    ):

        raise AIServiceError(
            "The target role must not contain personal information.",
            code="INVALID_TARGET_ROLE",
            status_code=400
        )

    # 6. Execute resume analysis.

    core = analyze_resume_core(
        safe_resume,
        target_role
    )

    # 7. Generate career guidance.

    guidance = generate_career_guidance(
        core
    )

    # 8. Combine and validate results.

    complete = combine_analysis(
        core,
        guidance
    )

    # 9. Filter generated personal information.

    complete = filter_output_privacy(
        complete
    )

    # 10. Validate filtered results again.

    complete = validate_complete_analysis(
        complete
    )

    if complete["target_role"] != target_role:

        raise AIServiceError(
            "The final target role is inconsistent.",
            code="ROLE_MISMATCH",
            status_code=502
        )

    # 11. Aggregate performance metadata.

    metadata = build_metadata(
        core,
        guidance,
        start,
        redactions
    )

    # 12. Return complete analysis.

    return {
        "analysis": create_legacy_analysis(
            complete
        ),

        "advanced_analysis": complete,

        "metadata": metadata
    }