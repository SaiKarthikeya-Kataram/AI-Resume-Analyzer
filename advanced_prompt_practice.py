import json
import time

from analysis_prompts import (
    get_available_tasks,
    build_task_messages
)

from analysis_schemas import (
    CareerRoadmap,
    RoleRequirements
)

from ai_service import (
    get_ai_client,
    request_ai_with_retry,
    AIServiceError,
    OLLAMA_MODEL,
    OLLAMA_CONTEXT_LENGTH,
    OLLAMA_MAX_OUTPUT_TOKENS
)

from ai_optimizer import (
    calculate_context_budget
)


# ==========================================
# 1. REUSABLE STRUCTURED AI REQUEST
# ==========================================

def execute_structured_task(
    task,
    user_data,
    response_model
):

    messages = build_task_messages(
        task,
        user_data
    )

    schema = response_model.model_json_schema()

    context_budget = calculate_context_budget(
        messages=messages,
        context_length=OLLAMA_CONTEXT_LENGTH,
        max_output_tokens=OLLAMA_MAX_OUTPUT_TOKENS,
        safety_margin=256
    )

    if not context_budget["within_budget"]:

        raise ValueError(
            "Task exceeds the estimated context budget."
        )

    client = get_ai_client()

    start_time = time.perf_counter()

    retry_result = request_ai_with_retry(
        client,
        messages,
        schema
    )

    response = retry_result["result"]

    elapsed_time = (
        time.perf_counter() - start_time
    )

    if not response.done or response.done_reason == "length":

        raise ValueError(
            "AI generated an incomplete response."
        )

    if (
        not response.message.content
        or not response.message.content.strip()
    ):

        raise ValueError(
            "AI returned an empty response."
        )

    result = response_model.model_validate_json(
        response.message.content
    )

    # Validate the returned role when applicable.

    if hasattr(result, "target_role"):

        if result.target_role != user_data["target_role"]:

            raise ValueError(
                "Returned target role does not match."
            )

    input_tokens = response.prompt_eval_count
    output_tokens = response.eval_count

    total_tokens = (
        input_tokens + output_tokens
        if input_tokens is not None
        and output_tokens is not None
        else None
    )

    return {
        "task": task,

        "result": result.model_dump(),

        "metadata": {
            "model": OLLAMA_MODEL,

            "response_time": round(
                elapsed_time, 2
            ),

            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,

            "attempts": retry_result["attempts"],
            "retries": retry_result["retries"],

            "api_cost": 0
        }
    }


# ==========================================
# 2. DISPLAY TASK RESULT
# ==========================================

def display_task_result(result):

    print("\n" + "=" * 60)

    print(
        f"TASK: {result['task'].upper()}"
    )

    print("=" * 60)

    print(
        json.dumps(
            result["result"],
            indent=4,
            ensure_ascii=False
        )
    )

    print("\nAI PERFORMANCE:")

    for key, value in result["metadata"].items():

        print(f"{key}: {value}")

    print("\nStructured Validation: PASSED")
    print("Input Security Screening: PASSED")


# ==========================================
# 3. MAIN PRACTICE PROGRAM
# ==========================================

def main():

    print("=" * 60)
    print("DAY 7 - ADVANCED PROMPT ENGINEERING")
    print("=" * 60)

    print("\nAvailable AI Tasks:")

    for number, task in enumerate(
        get_available_tasks(),
        start=1
    ):

        print(f"{number}. {task}")

    target_role = input(
        "\nEnter any IT job role: "
    ).strip()

    try:

        # Task 1: Dynamic role requirements.

        role_result = execute_structured_task(
            task="role_requirements",

            user_data={
                "target_role": target_role
            },

            response_model=RoleRequirements
        )

        display_task_result(role_result)

        # Task 2: Synthetic career roadmap example.
        # These skills are practice inputs,
        # not extracted from a real resume.

        print(
            "\nRunning synthetic AI Engineer "
            "roadmap demonstration..."
        )

        roadmap_result = execute_structured_task(
            task="career_roadmap",

            user_data={
                "target_role": "AI Engineer",

                "documented_skills": [
                    "Python",
                    "SQL",
                    "Git"
                ],

                "skill_gaps": [
                    "Machine Learning",
                    "PyTorch"
                ]
            },

            response_model=CareerRoadmap
        )

        display_task_result(roadmap_result)

        print("\n" + "=" * 60)
        print("ADVANCED PROMPT ENGINEERING SUMMARY")
        print("=" * 60)

        print(
            f"Available Tasks: "
            f"{len(get_available_tasks())}"
        )

        print("Completed AI Tasks: 2")

        print(
            f"Total Response Time: "
            f"{round(role_result['metadata']['response_time'] + roadmap_result['metadata']['response_time'], 2)} seconds"
        )

        print("AI API Charges: INR 0")

        print("Prompt Registry: PASSED")
        print("Structured Responses: PASSED")
        print("Local AI Integration: PASSED")

    except AIServiceError as error:

        print(
            f"\nAI Service Error: {error}"
        )

        print(
            f"Error Code: {error.code}"
        )

    except ValueError as error:

        print(
            f"\nValidation Error: {error}"
        )


if __name__ == "__main__":
    main()