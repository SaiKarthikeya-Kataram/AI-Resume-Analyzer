
from ai_service import (
    analyze_resume,
    validate_ai_input,
    validate_input_security,
    AIServiceError
)

from resume_privacy import (
    validate_consent,
    redact_personal_information,
    log_privacy_event,
    PrivacyError
)


def analyze_resume_privately(
    resume_text,
    target_role,
    consent=False
):

    # 1. Require explicit consent.
    try:

        validate_consent(consent)

    except PrivacyError:

        log_privacy_event(
            "CONSENT_REJECTED"
        )

        raise

    log_privacy_event(
        "CONSENT_ACCEPTED"
    )

    # 2. Validate original input.
    try:

        resume_text, target_role = validate_ai_input(
            resume_text,
            target_role
        )

    except AIServiceError as error:

        error.status_code = 400
        raise

    # 3. Screen original input before redaction.
    validate_input_security(
        resume_text,
        target_role
    )

    # 4. Redact personal resume information.
    filtered_resume = redact_personal_information(
        resume_text
    )

    filtered_role = redact_personal_information(
        target_role
    )

    # 5. Reject personal information in target role.
    if (
        filtered_role["metadata"]["total_redactions"]
        > 0
    ):

        raise PrivacyError(
            "Enter a job role without personal "
            "contact information.",
            "INVALID_TARGET_ROLE"
        )

    safe_resume = filtered_resume["text"]

    log_privacy_event(
        "PRIVACY_FILTER_COMPLETED"
    )

    # 6. Generate local AI analysis.
    log_privacy_event(
        "AI_ANALYSIS_STARTED"
    )

    try:

        result = analyze_resume(
            safe_resume,
            target_role
        )

    except AIServiceError:

        log_privacy_event(
            "AI_ANALYSIS_FAILED"
        )

        raise

    # 7. Screen free-text recommendation.
    recommendation = result["analysis"][
        "career_recommendation"
    ]

    filtered_recommendation = (
        redact_personal_information(
            recommendation
        )
    )

    result["analysis"]["career_recommendation"] = (
        filtered_recommendation["text"]
    )

    # 8. Add privacy metadata.
    result["metadata"]["privacy"] = {
        "consent_provided": True,
        "privacy_filter_applied": True,
        "resume_redactions": (
            filtered_resume["metadata"]
        ),
        "recommendation_redactions": (
            filtered_recommendation[
                "metadata"
            ]["total_redactions"]
        ),
        "external_ai_provider_used": False
    }

    log_privacy_event(
        "AI_ANALYSIS_COMPLETED"
    )

    return result
