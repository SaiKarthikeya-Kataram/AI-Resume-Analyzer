
import re
import logging


# ==========================================
# 1. PERSONAL INFORMATION PATTERNS
# ==========================================

EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@"
    r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

PHONE_PATTERN = re.compile(
    r"(?<!\w)"
    r"(?:\+91[\s-]?)?"
    r"[6-9]\d{4}[\s-]?\d{5}"
    r"(?!\w)"
)

PERSONAL_FIELD_PATTERN = re.compile(
    r"^[ \t]*("
    r"full name|name|candidate name|"
    r"email address|email|"
    r"phone number|phone|mobile|"
    r"contact number|"
    r"home address|permanent address|address|"
    r"date of birth|dob|"
    r"aadhaar number|aadhaar|aadhar|"
    r"pan number|pan|passport number"
    r")[ \t]*:[ \t]*[^\r\n]*",
    re.IGNORECASE | re.MULTILINE
)


# ==========================================
# 2. PRIVACY EXCEPTION
# ==========================================

class PrivacyError(Exception):

    def __init__(
        self,
        message,
        code="PRIVACY_ERROR"
    ):

        super().__init__(message)

        self.code = code
        self.status_code = 400


# ==========================================
# 3. VALIDATE USER CONSENT
# ==========================================

def validate_consent(consent):

    if consent is not True:

        raise PrivacyError(
            "Your consent is required before AI analysis.",
            "CONSENT_REQUIRED"
        )


# ==========================================
# 4. REDACT PERSONAL INFORMATION
# ==========================================

def redact_personal_information(text):

    if not isinstance(text, str):

        raise PrivacyError(
            "Input must be valid text.",
            "INVALID_TEXT"
        )

    # Redact explicitly labelled personal fields.
    text, field_count = PERSONAL_FIELD_PATTERN.subn(
        lambda match: (
            f"{match.group(1)}: [REDACTED]"
        ),
        text
    )

    # Redact remaining email addresses.
    text, email_count = EMAIL_PATTERN.subn(
        "[EMAIL_REDACTED]",
        text
    )

    # Redact remaining Indian mobile numbers.
    text, phone_count = PHONE_PATTERN.subn(
        "[PHONE_REDACTED]",
        text
    )

    total_redactions = (
        field_count
        + email_count
        + phone_count
    )

    return {
        "text": text,
        "metadata": {
            "personal_fields_redacted": field_count,
            "emails_redacted": email_count,
            "phones_redacted": phone_count,
            "total_redactions": total_redactions
        }
    }


# ==========================================
# 5. PRIVACY-SAFE LOGGING
# ==========================================

ALLOWED_EVENTS = {
    "CONSENT_ACCEPTED",
    "CONSENT_REJECTED",
    "PRIVACY_FILTER_COMPLETED",
    "AI_ANALYSIS_STARTED",
    "AI_ANALYSIS_COMPLETED",
    "AI_ANALYSIS_FAILED"
}


def log_privacy_event(event):

    if event not in ALLOWED_EVENTS:

        raise ValueError(
            "Unsupported privacy event."
        )

    logger = logging.getLogger(
        "resumeai.privacy"
    )

    logger.info(
        "Privacy event: %s",
        event
    )
