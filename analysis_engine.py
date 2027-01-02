import time

from pydantic import ValidationError

from analysis_prompts import build_task_messages

from analysis_schemas import (
    ResumeProfile,
    RoleRequirements,
    SkillGapAnalysis,
    MatchScore,
    StrengthsWeaknesses
)

from ai_service import (
    AIServiceError,
    get_ai_client,
    request_ai_with_retry,
    validate_ai_input,
    validate_input_security,
    OLLAMA_MODEL,
    OLLAMA_CONTEXT_LENGTH,
    OLLAMA_MAX_OUTPUT_TOKENS
)

from ai_optimizer import (
    optimize_resume_text,
    calculate_context_budget
)

from skill_normalization_practice import (
    normalize_skill,
    normalize_skill_list
)

from skill_classification_practice import (
    classify_skill
)


# ==========================================
# 1. REUSABLE STRUCTURED AI REQUEST
# ==========================================

def execute_ai_task(task, user_data, response_model):

    messages = build_task_messages(task, user_data)

    schema = response_model.model_json_schema()

    budget = calculate_context_budget(
        messages=messages,
        context_length=OLLAMA_CONTEXT_LENGTH,
        max_output_tokens=OLLAMA_MAX_OUTPUT_TOKENS,
        safety_margin=256
    )

    if not budget["within_budget"]:
        raise AIServiceError(
            "Analysis exceeds the estimated context limit.",
            code="CONTEXT_LIMIT_EXCEEDED",
            status_code=400
        )

    client = get_ai_client()
    start = time.perf_counter()

    retry_result = request_ai_with_retry(
        client,
        messages,
        schema
    )

    response = retry_result["result"]

    if not response.done or response.done_reason == "length":
        raise AIServiceError(
            "AI returned an incomplete response.",
            code="INCOMPLETE_AI_RESPONSE",
            status_code=502
        )

    content = response.message.content

    if not content or not content.strip():
        raise AIServiceError(
            "AI returned an empty response.",
            code="EMPTY_AI_RESPONSE",
            status_code=502
        )

    try:
        result = response_model.model_validate_json(content)

    except ValidationError:
        raise AIServiceError(
            "AI response failed structured validation.",
            code="INVALID_AI_RESPONSE",
            status_code=502
        ) from None

    if hasattr(result, "target_role"):
        if result.target_role != user_data.get("target_role"):
            raise AIServiceError(
                "AI returned an incorrect target role.",
                code="ROLE_MISMATCH",
                status_code=502
            )

    return {
        "result": result.model_dump(),

        "metadata": {
            "task": task,
            "model": OLLAMA_MODEL,
            "response_time": round(
                time.perf_counter() - start, 2
            ),
            "input_tokens": response.prompt_eval_count,
            "output_tokens": response.eval_count,
            "attempts": retry_result["attempts"],
            "retries": retry_result["retries"],
            "api_cost": 0
        }
    }


# ==========================================
# 2. RESUME EVIDENCE VALIDATION
# ==========================================

def normalize_evidence(text):

    return " ".join(text.casefold().split())


def validate_resume_profile(profile, resume_text):

    validated = ResumeProfile.model_validate(profile)

    normalized_resume = normalize_evidence(resume_text)

    for field, values in validated.model_dump().items():

        seen = set()

        for value in values:

            normalized_value = normalize_evidence(value)

            if normalized_value in seen:
                raise AIServiceError(
                    "Duplicate resume information detected.",
                    code="DUPLICATE_RESUME_INFORMATION",
                    status_code=502
                )

            if normalized_value not in normalized_resume:
                raise AIServiceError(
                    "AI generated unsupported resume information.",
                    code="UNSUPPORTED_RESUME_INFORMATION",
                    status_code=502
                )

            seen.add(normalized_value)

    technical = {
        normalize_skill(skill).casefold()
        for skill in validated.technical_skills
    }

    professional = {
        normalize_skill(skill).casefold()
        for skill in validated.professional_skills
    }

    if technical & professional:
        raise AIServiceError(
            "Overlapping skill categories detected.",
            code="INVALID_SKILL_CLASSIFICATION",
            status_code=502
        )

    return validated.model_dump()


# ==========================================
# 3. EXTRACT RESUME INFORMATION
# ==========================================

def extract_resume_profile(resume_text):

    response = execute_ai_task(
        task="resume_extraction",
        user_data={
            "resume_text": resume_text
        },
        response_model=ResumeProfile
    )

    response["result"] = validate_resume_profile(
        response["result"],
        resume_text
    )

    return response


# ==========================================
# 4. NORMALIZE ROLE REQUIREMENTS
# ==========================================

def normalize_role_requirements(role_data):

    validated = RoleRequirements.model_validate(role_data)

    requirements = []
    seen = set()

    for requirement in validated.requirements:

        item = requirement.model_dump()

        item["skill"] = normalize_skill(item["skill"])

        key = item["skill"].casefold()

        if key in seen:
            raise AIServiceError(
                "Duplicate role requirements detected.",
                code="DUPLICATE_ROLE_REQUIREMENTS",
                status_code=502
            )

        seen.add(key)
        requirements.append(item)

    return RoleRequirements.model_validate({
        "target_role": validated.target_role,
        "requirements": requirements
    }).model_dump()


# ==========================================
# 5. GENERATE ROLE REQUIREMENTS
# ==========================================

def generate_role_requirements(target_role):

    response = execute_ai_task(
        task="role_requirements",
        user_data={
            "target_role": target_role
        },
        response_model=RoleRequirements
    )

    response["result"] = normalize_role_requirements(
        response["result"]
    )

    return response


# ==========================================
# 6. DETAILED SKILL GAP ANALYSIS
# ==========================================

def analyze_skill_gaps(
    resume_text,
    resume_profile,
    role_requirements
):

    profile = ResumeProfile.model_validate(
        resume_profile
    )

    role = RoleRequirements.model_validate(
        role_requirements
    )

    original_skills = (
        profile.technical_skills
        + profile.professional_skills
    )

    assessments = []

    for requirement in role.requirements:

        required_skill = requirement.skill

        normalized_required = normalize_skill(
            required_skill
        ).casefold()

        candidates = [required_skill]

        # Find equivalent names in the resume profile.
        # Example: ML and Machine Learning.

        for skill in original_skills:

            if (
                normalize_skill(skill).casefold()
                == normalized_required
                and skill not in candidates
            ):
                candidates.append(skill)

        evidence = []
        statuses = []

        for candidate in candidates:

            classification = classify_skill(
                candidate,
                resume_text,
                requirement.category
            )

            statuses.append(
                classification["status"]
            )

            for line in classification["evidence"]:

                if line not in evidence:
                    evidence.append(line)

        # Conservative handling of ambiguous evidence.

        if "needs_review" in statuses:
            status = "needs_review"

        elif "mentioned" in statuses:
            status = "mentioned"

        else:
            status = "not_found"

        assessments.append({
            "skill": required_skill,
            "category": requirement.category,
            "priority": requirement.priority,
            "status": status,
            "evidence": [
                line[:600]
                for line in evidence[:5]
            ] if status != "not_found" else []
        })

    return SkillGapAnalysis.model_validate({
        "assessments": assessments
    }).model_dump()


# ==========================================
# 7. CALCULATE MATCH SCORE
# ==========================================

def calculate_match_score(skill_gap_analysis):

    validated = SkillGapAnalysis.model_validate(
        skill_gap_analysis
    )

    assessments = validated.assessments

    total = len(assessments)

    matched = sum(
        item.status == "mentioned"
        for item in assessments
    )

    missing = sum(
        item.status == "not_found"
        for item in assessments
    )

    needs_review = sum(
        item.status == "needs_review"
        for item in assessments
    )

    score = round(
        matched / total * 100,
        2
    )

    return MatchScore.model_validate({
        "total_required": total,
        "matched": matched,
        "missing": missing,
        "needs_review": needs_review,
        "score": score
    }).model_dump()


# ==========================================
# 8. PRIORITIZE SKILL GAPS
# ==========================================

def prioritize_skill_gaps(skill_gap_analysis):

    validated = SkillGapAnalysis.model_validate(
        skill_gap_analysis
    )

    priority_order = {
        "high": 0,
        "medium": 1,
        "low": 2
    }

    gaps = [
        item.model_dump()
        for item in validated.assessments
        if item.status != "mentioned"
    ]

    return sorted(
        gaps,
        key=lambda item: priority_order[item["priority"]]
    )


# ==========================================
# 9. STRENGTHS AND WEAKNESSES
# ==========================================

def generate_resume_feedback(skill_gap_analysis):

    validated = SkillGapAnalysis.model_validate(
        skill_gap_analysis
    )

    strengths = []
    weaknesses = []

    for item in validated.assessments:

        if item.status == "mentioned":

            strengths.append({
                "title": f"{item.skill} evidence",
                "explanation": (
                    f"The resume contains evidence mentioning "
                    f"{item.skill}, a relevant role requirement."
                ),
                "evidence": item.evidence[:3]
            })

    prioritized_gaps = prioritize_skill_gaps(
        skill_gap_analysis
    )

    for item in prioritized_gaps:

        skill = item["skill"]

        if item["status"] == "needs_review":

            explanation = (
                f"The resume mentions {skill}, but the "
                "context requires clarification. Include "
                "genuine practical evidence if available."
            )

        else:

            explanation = (
                f"No clear resume evidence was found for "
                f"{skill}. Consider learning this skill "
                "or documenting genuine existing experience."
            )

        weaknesses.append({
            "title": f"{skill} improvement area",
            "explanation": explanation,
            "evidence": item["evidence"][:3]
        })

    return StrengthsWeaknesses.model_validate({
        "strengths": strengths[:5],
        "weaknesses": weaknesses[:5]
    }).model_dump()


# ==========================================
# 10. COMPLETE CORE ANALYSIS PIPELINE
# ==========================================

def analyze_resume_core(safe_resume_text, target_role):

    """
    Internal analysis engine.

    Input must already have passed consent,
    privacy filtering and document processing.

    Do not expose this function directly
    as a public Flask route.
    """

    start = time.perf_counter()

    resume_text, target_role = validate_ai_input(
        safe_resume_text,
        target_role
    )

    validate_input_security(
        resume_text,
        target_role
    )

    resume_text = optimize_resume_text(resume_text)

    # Step 1: Extract documented information.

    profile_response = extract_resume_profile(
        resume_text
    )

    profile = profile_response["result"]

    # Step 2: Understand the target job role.

    role_response = generate_role_requirements(
        target_role
    )

    requirements = role_response["result"]

    # Step 3: Compare resume evidence.

    skill_gaps = analyze_skill_gaps(
        resume_text,
        profile,
        requirements
    )

    # Step 4: Calculate transparent score.

    match_score = calculate_match_score(
        skill_gaps
    )

    # Step 5: Prioritize improvement areas.

    prioritized_gaps = prioritize_skill_gaps(
        skill_gaps
    )

    # Step 6: Generate evidence-based feedback.

    feedback = generate_resume_feedback(
        skill_gaps
    )

    # Step 7: Normalize documented skill names.

    normalized_skills = normalize_skill_list(
        profile["technical_skills"]
        + profile["professional_skills"]
    )

    return {
        "target_role": target_role,

        "resume_profile": profile,

        "role_requirements": requirements,

        "skill_gap_analysis": skill_gaps,

        "match_score": match_score,

        "prioritized_gaps": prioritized_gaps,

        "normalized_skills": normalized_skills,

        "feedback": feedback,

        "metadata": {
            "provider": "ollama",
            "model": OLLAMA_MODEL,
            "local_inference": True,
            "api_cost": 0,

            "response_time": round(
                time.perf_counter() - start,
                2
            ),

            "ai_tasks": [
                profile_response["metadata"],
                role_response["metadata"]
            ]
        }
    }