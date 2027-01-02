from typing import Literal, Annotated

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator
)


# ==========================================
# 1. REUSABLE FIELD TYPES
# ==========================================

ShortText = Annotated[
    str,
    Field(min_length=1, max_length=150)
]

Description = Annotated[
    str,
    Field(min_length=1, max_length=600)
]

Priority = Literal[
    "high",
    "medium",
    "low"
]

Difficulty = Literal[
    "beginner",
    "intermediate",
    "advanced"
]

EvidenceStatus = Literal[
    "mentioned",
    "needs_review",
    "not_found"
]


# ==========================================
# 2. BASE SCHEMA
# ==========================================

class StrictSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        str_strip_whitespace=True
    )


# ==========================================
# 3. RESUME PROFILE
# ==========================================

class ResumeProfile(StrictSchema):

    education: list[ShortText] = Field(
        max_length=5
    )

    technical_skills: list[ShortText] = Field(
        max_length=50
    )

    professional_skills: list[ShortText] = Field(
        max_length=15
    )

    work_experience: list[Description] = Field(
        max_length=10
    )

    projects: list[Description] = Field(
        max_length=10
    )

    certifications: list[ShortText] = Field(
        max_length=10
    )

    achievements: list[Description] = Field(
        max_length=10
    )


# ==========================================
# 4. TARGET ROLE REQUIREMENTS
# ==========================================

class SkillRequirement(StrictSchema):

    skill: ShortText

    category: ShortText

    priority: Priority

    reason: Description


class RoleRequirements(StrictSchema):

    target_role: str = Field(
        min_length=1,
        max_length=100
    )

    requirements: list[SkillRequirement] = Field(
        min_length=1,
        max_length=30
    )


# ==========================================
# 5. SKILL GAP ANALYSIS
# ==========================================

class SkillAssessment(StrictSchema):

    skill: ShortText

    category: ShortText

    priority: Priority

    status: EvidenceStatus

    evidence: list[Description] = Field(
        max_length=5
    )

    @model_validator(mode="after")
    def validate_evidence(self):

        if self.status == "not_found" and self.evidence:

            raise ValueError(
                "Not-found skills cannot have evidence."
            )

        if (
            self.status in ["mentioned", "needs_review"]
            and not self.evidence
        ):

            raise ValueError(
                "Mentioned or reviewable skills require evidence."
            )

        return self


class SkillGapAnalysis(StrictSchema):

    assessments: list[SkillAssessment] = Field(
        min_length=1,
        max_length=30
    )


# ==========================================
# 6. MATCH SCORE
# ==========================================

class MatchScore(StrictSchema):

    total_required: int = Field(
        ge=1,
        le=30
    )

    matched: int = Field(ge=0)

    missing: int = Field(ge=0)

    needs_review: int = Field(ge=0)

    score: float = Field(
        ge=0,
        le=100
    )

    @model_validator(mode="after")
    def validate_score(self):

        total = (
            self.matched
            + self.missing
            + self.needs_review
        )

        if total != self.total_required:

            raise ValueError(
                "Skill counts do not match total requirements."
            )

        expected_score = round(
            self.matched / self.total_required * 100,
            2
        )

        if abs(self.score - expected_score) > 0.000001:

            raise ValueError(
                "Match score does not match skill counts."
            )

        return self


# ==========================================
# 7. STRENGTHS AND WEAKNESSES
# ==========================================

class ResumeFeedback(StrictSchema):

    title: ShortText

    explanation: Description

    evidence: list[Description] = Field(
        max_length=3
    )


class StrengthsWeaknesses(StrictSchema):

    strengths: list[ResumeFeedback] = Field(
        max_length=5
    )

    weaknesses: list[ResumeFeedback] = Field(
        max_length=5
    )


# ==========================================
# 8. CAREER ROADMAP
# ==========================================

class RoadmapStage(StrictSchema):

    stage_number: int = Field(
        ge=1,
        le=10
    )

    title: ShortText

    duration_weeks: int = Field(
        ge=1,
        le=52
    )

    priority: Priority

    topics: list[ShortText] = Field(
        min_length=1,
        max_length=8
    )

    milestone: Description


class CareerRoadmap(StrictSchema):

    stages: list[RoadmapStage] = Field(
        max_length=10
    )

    @model_validator(mode="after")
    def validate_stage_order(self):

        actual = [
            stage.stage_number
            for stage in self.stages
        ]

        expected = list(
            range(1, len(self.stages) + 1)
        )

        if actual != expected:

            raise ValueError(
                "Roadmap stages must be sequential."
            )

        return self


# ==========================================
# 9. PROJECT RECOMMENDATIONS
# ==========================================

class ProjectRecommendation(StrictSchema):

    title: ShortText

    description: Description

    difficulty: Difficulty

    technologies: list[ShortText] = Field(
        min_length=1,
        max_length=8
    )

    skills_developed: list[ShortText] = Field(
        min_length=1,
        max_length=8
    )

    estimated_weeks: int = Field(
        ge=1,
        le=52
    )

    expected_outcome: Description


# ==========================================
# 10. INTERVIEW PREPARATION
# ==========================================

class InterviewQuestion(StrictSchema):

    question: Description

    category: Literal[
        "technical",
        "behavioral"
    ]

    difficulty: Difficulty

    related_skill: ShortText

    answer_guidance: list[Description] = Field(
        min_length=1,
        max_length=5
    )


# ==========================================
# 11. RESUME IMPROVEMENTS
# ==========================================

class ResumeImprovement(StrictSchema):

    section: ShortText

    issue: Description

    suggestion: Description

    priority: Priority


# ==========================================
# 12. CAREER RECOMMENDATIONS
# ==========================================

class CareerRecommendation(StrictSchema):

    title: ShortText

    recommendation: Description

    priority: Priority


# ==========================================
# 13. COMPLETE ANALYSIS SCHEMA
# ==========================================

class CompleteResumeAnalysis(StrictSchema):

    target_role: str = Field(
        min_length=1,
        max_length=100
    )

    resume_profile: ResumeProfile

    role_requirements: RoleRequirements

    skill_gap_analysis: SkillGapAnalysis

    match_score: MatchScore

    feedback: StrengthsWeaknesses

    career_roadmap: CareerRoadmap

    project_recommendations: list[
        ProjectRecommendation
    ] = Field(max_length=5)

    interview_questions: list[
        InterviewQuestion
    ] = Field(max_length=15)

    resume_improvements: list[
        ResumeImprovement
    ] = Field(max_length=10)

    career_recommendations: list[
        CareerRecommendation
    ] = Field(max_length=5)

    @model_validator(mode="after")
    def validate_analysis_consistency(self):

        if (
            self.target_role
            != self.role_requirements.target_role
        ):

            raise ValueError(
                "Target roles must match."
            )

        requirements = (
            self.role_requirements.requirements
        )

        assessments = (
            self.skill_gap_analysis.assessments
        )

        required_skills = {
            item.skill.casefold(): item
            for item in requirements
        }

        assessed_skills = {
            item.skill.casefold(): item
            for item in assessments
        }

        if len(required_skills) != len(requirements):

            raise ValueError(
                "Duplicate role requirements detected."
            )

        if len(assessed_skills) != len(assessments):

            raise ValueError(
                "Duplicate skill assessments detected."
            )

        if required_skills.keys() != assessed_skills.keys():

            raise ValueError(
                "Required and assessed skills must match."
            )

        for key, requirement in required_skills.items():

            assessment = assessed_skills[key]

            if requirement.priority != assessment.priority:

                raise ValueError(
                    "Skill priorities must match."
                )

            if requirement.category != assessment.category:

                raise ValueError(
                    "Skill categories must match."
                )

        matched = sum(
            item.status == "mentioned"
            for item in assessments
        )

        missing = sum(
            item.status == "not_found"
            for item in assessments
        )

        review = sum(
            item.status == "needs_review"
            for item in assessments
        )

        if (
            self.match_score.total_required
            != len(requirements)
            or self.match_score.matched != matched
            or self.match_score.missing != missing
            or self.match_score.needs_review != review
        ):

            raise ValueError(
                "Match score counts do not match assessments."
            )

        return self