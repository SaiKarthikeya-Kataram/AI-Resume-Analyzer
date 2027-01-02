import time

from pydantic import Field, ValidationError

from analysis_engine import execute_ai_task

from analysis_schemas import (
    StrictSchema,
    ResumeProfile,
    RoleRequirements,
    SkillGapAnalysis,
    MatchScore,
    CareerRecommendation,
    CareerRoadmap,
    ProjectRecommendation,
    InterviewQuestion,
    ResumeImprovement
)

from ai_service import AIServiceError

from skill_normalization_practice import (
    normalize_skill_list
)

from resume_privacy import redact_personal_information


# ==========================================
# 1. STRUCTURED RESPONSE SCHEMAS
# ==========================================

class CareerRecommendationsResponse(StrictSchema):

    career_recommendations: list[
        CareerRecommendation
    ] = Field(min_length=1, max_length=3)


class ProjectRecommendationsResponse(StrictSchema):

    project_recommendations: list[
        ProjectRecommendation
    ] = Field(min_length=1, max_length=2)


class InterviewPreparationResponse(StrictSchema):

    interview_questions: list[
        InterviewQuestion
    ] = Field(min_length=1, max_length=3)


class ResumeImprovementsResponse(StrictSchema):

    resume_improvements: list[
        ResumeImprovement
    ] = Field(min_length=1, max_length=3)


# ==========================================
# 2. VALIDATE CORE ANALYSIS INPUT
# ==========================================

def validate_core_analysis(core_analysis):

    if not isinstance(core_analysis, dict):

        raise AIServiceError(
            "Invalid core analysis.",
            code="INVALID_CORE_ANALYSIS",
            status_code=400
        )

    required_fields = {
        "target_role",
        "resume_profile",
        "role_requirements",
        "skill_gap_analysis",
        "match_score"
    }

    if not required_fields.issubset(core_analysis):

        raise AIServiceError(
            "Core analysis is incomplete.",
            code="INCOMPLETE_CORE_ANALYSIS",
            status_code=400
        )

    try:

        profile = ResumeProfile.model_validate(
            core_analysis["resume_profile"]
        )

        requirements = RoleRequirements.model_validate(
            core_analysis["role_requirements"]
        )

        gaps = SkillGapAnalysis.model_validate(
            core_analysis["skill_gap_analysis"]
        )

        score = MatchScore.model_validate(
            core_analysis["match_score"]
        )

    except ValidationError:

        raise AIServiceError(
            "Core analysis failed validation.",
            code="INVALID_CORE_ANALYSIS",
            status_code=400
        ) from None

    if core_analysis["target_role"] != requirements.target_role:

        raise AIServiceError(
            "Target role mismatch.",
            code="ROLE_MISMATCH",
            status_code=400
        )

    requirement_map = {
        item.skill.casefold(): item
        for item in requirements.requirements
    }

    assessment_map = {
        item.skill.casefold(): item
        for item in gaps.assessments
    }

    if (
        len(requirement_map) != len(requirements.requirements)
        or len(assessment_map) != len(gaps.assessments)
        or requirement_map.keys() != assessment_map.keys()
    ):

        raise AIServiceError(
            "Skill assessments are inconsistent.",
            code="INVALID_CORE_ANALYSIS",
            status_code=400
        )

    for key, requirement in requirement_map.items():

        assessment = assessment_map[key]

        if (
            requirement.priority != assessment.priority
            or requirement.category != assessment.category
        ):

            raise AIServiceError(
                "Skill assessment metadata is inconsistent.",
                code="INVALID_CORE_ANALYSIS",
                status_code=400
            )

    matched = sum(
        item.status == "mentioned"
        for item in gaps.assessments
    )

    missing = sum(
        item.status == "not_found"
        for item in gaps.assessments
    )

    review = sum(
        item.status == "needs_review"
        for item in gaps.assessments
    )

    if (
        score.total_required != len(gaps.assessments)
        or score.matched != matched
        or score.missing != missing
        or score.needs_review != review
    ):

        raise AIServiceError(
            "Match score is inconsistent.",
            code="INVALID_CORE_ANALYSIS",
            status_code=400
        )

    return {
        "target_role": requirements.target_role,
        "resume_profile": profile.model_dump(),
        "role_requirements": requirements.model_dump(),
        "skill_gap_analysis": gaps.model_dump(),
        "match_score": score.model_dump()
    }


# ==========================================
# 3. PREPARE COMPACT CAREER CONTEXT
# ==========================================

def prepare_career_context(core_analysis):

    core = validate_core_analysis(core_analysis)

    profile = core["resume_profile"]

    assessments = core[
        "skill_gap_analysis"
    ]["assessments"]

    documented_skills = normalize_skill_list(
        profile["technical_skills"]
        + profile["professional_skills"]
    )

    # Exclude known ambiguous or unsupported
    # role-specific skills from documented skills.

    uncertain = {
        item["skill"].casefold()
        for item in assessments
        if item["status"] != "mentioned"
    }

    documented_skills = [
        skill for skill in documented_skills
        if skill.casefold() not in uncertain
    ]

    priority_order = {
        "high": 0,
        "medium": 1,
        "low": 2
    }

    ordered_gaps = sorted(
        [
            item for item in assessments
            if item["status"] != "mentioned"
        ],
        key=lambda item: priority_order[
            item["priority"]
        ]
    )

    skill_gaps = [
        {
            "skill": item["skill"],
            "priority": item["priority"],
            "status": item["status"]
        }
        for item in ordered_gaps
    ]

    # Keep prompts compact for the local model.

    compact_profile = {
        field: [
            value[:150] for value in values[:5]
        ]
        for field, values in profile.items()
    }

    compact_assessments = [
        {
            "skill": item["skill"],
            "priority": item["priority"],
            "status": item["status"]
        }
        for item in assessments[:15]
    ]

    compact_requirements = [
        {
            "skill": item["skill"],
            "category": item["category"],
            "priority": item["priority"]
        }
        for item in core[
            "role_requirements"
        ]["requirements"][:15]
    ]

    return {
        "target_role": core["target_role"],
        "documented_skills": documented_skills[:20],
        "skill_gaps": skill_gaps[:10],
        "existing_projects": profile["projects"][:5],
        "resume_profile": compact_profile,
        "role_requirements": compact_requirements,
        "skill_assessments": compact_assessments
    }


# ==========================================
# 4. CAREER RECOMMENDATIONS
# ==========================================

def generate_career_recommendations(context):

    return execute_ai_task(
        task="career_recommendations",

        user_data={
            "target_role": context["target_role"],
            "resume_profile": context["resume_profile"],
            "skill_assessments": context["skill_assessments"]
        },

        response_model=CareerRecommendationsResponse
    )


# ==========================================
# 5. CAREER ROADMAP AND MILESTONES
# ==========================================

def generate_career_roadmap(context):

    return execute_ai_task(
        task="career_roadmap",

        user_data={
            "target_role": context["target_role"],
            "documented_skills": context["documented_skills"],
            "skill_gaps": context["skill_gaps"]
        },

        response_model=CareerRoadmap
    )


# ==========================================
# 6. PROJECT RECOMMENDATIONS
# ==========================================

def generate_project_recommendations(context):

    return execute_ai_task(
        task="project_recommendations",

        user_data={
            "target_role": context["target_role"],
            "documented_skills": context["documented_skills"],
            "skill_gaps": context["skill_gaps"],
            "existing_projects": context["existing_projects"]
        },

        response_model=ProjectRecommendationsResponse
    )


# ==========================================
# 7. INTERVIEW QUESTIONS AND GUIDANCE
# ==========================================

def generate_interview_preparation(context):

    return execute_ai_task(
        task="interview_preparation",

        user_data={
            "target_role": context["target_role"],
            "documented_skills": context["documented_skills"],
            "skill_gaps": context["skill_gaps"]
        },

        response_model=InterviewPreparationResponse
    )


# ==========================================
# 8. RESUME IMPROVEMENT SUGGESTIONS
# ==========================================

def generate_resume_improvements(context):

    return execute_ai_task(
        task="resume_improvements",

        user_data={
            "target_role": context["target_role"],
            "resume_profile": context["resume_profile"],
            "role_requirements": context["role_requirements"]
        },

        response_model=ResumeImprovementsResponse
    )


# ==========================================
# 9. ADDITIONAL RESPONSE VALIDATION
# ==========================================

def validate_unique_items(items, field):

    seen = set()

    for item in items:

        value = " ".join(
            item[field].casefold().split()
        )

        if value in seen:

            raise AIServiceError(
                "Duplicate career guidance detected.",
                code="DUPLICATE_GUIDANCE",
                status_code=502
            )

        seen.add(value)

    return items


def validate_project_recommendations(
    projects,
    existing_projects
):

    validate_unique_items(projects, "title")

    existing = {
        " ".join(project.casefold().split())
        for project in existing_projects
    }

    for project in projects:

        title = " ".join(
            project["title"].casefold().split()
        )

        if title in existing:

            raise AIServiceError(
                "AI recommended an existing project.",
                code="DUPLICATE_PROJECT",
                status_code=502
            )

    return projects


# ==========================================
# 10. COMPLETE CAREER GUIDANCE PIPELINE
# ==========================================

def generate_career_guidance(core_analysis):

    """
    Internal service.

    Only use with a core analysis produced
    from consented, privacy-filtered input.
    """

    start = time.perf_counter()

    context = prepare_career_context(
        core_analysis
    )

    recommendations = generate_career_recommendations(
        context
    )

    roadmap = generate_career_roadmap(
        context
    )

    projects = generate_project_recommendations(
        context
    )

    interview = generate_interview_preparation(
        context
    )

    improvements = generate_resume_improvements(
        context
    )

    career_items = validate_unique_items(
        recommendations["result"]["career_recommendations"],
        "title"
    )

    project_items = validate_project_recommendations(
        projects["result"]["project_recommendations"],
        context["existing_projects"]
    )

    interview_items = validate_unique_items(
        interview["result"]["interview_questions"],
        "question"
    )

    improvement_items = validate_unique_items(
        improvements["result"]["resume_improvements"],
        "issue"
    )

    roadmap_result = CareerRoadmap.model_validate(
        roadmap["result"]
    ).model_dump()

    total_weeks = sum(
        stage["duration_weeks"]
        for stage in roadmap_result["stages"]
    )

    tasks = [
        recommendations["metadata"],
        roadmap["metadata"],
        projects["metadata"],
        interview["metadata"],
        improvements["metadata"]
    ]

    return {
        "target_role": context["target_role"],

        "career_recommendations": career_items,

        "career_roadmap": roadmap_result,

        "project_recommendations": project_items,

        "interview_questions": interview_items,

        "resume_improvements": improvement_items,

        "roadmap_summary": {
            "total_stages": len(
                roadmap_result["stages"]
            ),
            "estimated_total_weeks": total_weeks
        },

        "metadata": {
            "provider": "ollama",
            "local_inference": True,
            "api_cost": 0,
            "total_ai_tasks": len(tasks),

            "response_time": round(
                time.perf_counter() - start,
                2
            ),

            "input_tokens": sum(
                task.get("input_tokens") or 0
                for task in tasks
            ),

            "output_tokens": sum(
                task.get("output_tokens") or 0
                for task in tasks
            ),

            "ai_tasks": tasks
        }
    }