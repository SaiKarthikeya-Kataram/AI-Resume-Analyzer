
import json

from ai_optimizer import (
    optimize_resume_text,
    estimate_tokens,
    calculate_context_budget,
    get_optimization_stats,
    calculate_output_speed
)

from ai_service import (
    analyze_resume,
    build_messages,
    AIServiceError
)


sample_resume = """
Name:     Sample Candidate


Education:     B.Tech Computer Science


Technical Skills:

    Python,     Flask,     SQL,     Git


Projects:

    - Python Calculator

    - Password Manager

    - AI-Powered Resume Analyzer
"""

target_role = "AI Engineer"


def main():

    # ======================================
    # TEST 1: TEXT OPTIMIZATION
    # ======================================

    print("=" * 50)
    print("TEST 1: TEXT OPTIMIZATION")
    print("=" * 50)

    optimized = optimize_resume_text(
        sample_resume
    )

    print(optimized)

    assert len(optimized) < len(sample_resume)

    assert "Python" in optimized
    assert "Flask" in optimized
    assert "SQL" in optimized
    assert "Git" in optimized
    assert "Password Manager" in optimized

    print("\nText optimization passed.")


    # ======================================
    # TEST 2: TOKEN ESTIMATION
    # ======================================

    print("\nTEST 2: TOKEN ESTIMATION")

    original_tokens = estimate_tokens(
        sample_resume
    )

    optimized_tokens = estimate_tokens(
        optimized
    )

    print("Original estimate:", original_tokens)
    print("Optimized estimate:", optimized_tokens)

    assert optimized_tokens < original_tokens
    assert estimate_tokens("") == 0

    print("Token estimation passed.")


    # ======================================
    # TEST 3: OPTIMIZATION STATISTICS
    # ======================================

    print("\nTEST 3: OPTIMIZATION STATISTICS")

    stats = get_optimization_stats(
        sample_resume,
        optimized
    )

    print(json.dumps(stats, indent=4))

    assert stats["removed_characters"] > 0
    assert stats["reduction_percentage"] > 0

    print("Optimization statistics passed.")


    # ======================================
    # TEST 4: VALID CONTEXT BUDGET
    # ======================================

    print("\nTEST 4: VALID CONTEXT BUDGET")

    messages = build_messages(
        optimized,
        target_role
    )

    budget = calculate_context_budget(
        messages
    )

    print(json.dumps(budget, indent=4))

    assert budget["within_budget"] is True

    print("Valid context budget accepted.")


    # ======================================
    # TEST 5: OVERSIZED CONTEXT
    # ======================================

    print("\nTEST 5: OVERSIZED CONTEXT")

    oversized_messages = [
        {
            "role": "user",
            "content": "Python " * 10000
        }
    ]

    oversized_budget = calculate_context_budget(
        oversized_messages
    )

    assert oversized_budget["within_budget"] is False

    print("Oversized context detected.")


    # ======================================
    # TEST 6: PERFORMANCE CALCULATION
    # ======================================

    print("\nTEST 6: PERFORMANCE CALCULATION")

    speed = calculate_output_speed(
        100,
        5
    )

    assert speed == 20.0
    assert calculate_output_speed(100, 0) == 0
    assert calculate_output_speed(None, 5) == 0

    print("Output speed:", speed, "tokens/sec")
    print("Performance calculation passed.")


    # ======================================
    # TEST 7: SERVICE CONTEXT REJECTION
    # ======================================

    print("\nTEST 7: SERVICE CONTEXT REJECTION")

    # Unicode input can require more tokens.
    oversized_resume = "技能" * 3000

    try:

        analyze_resume(
            oversized_resume,
            target_role
        )

    except AIServiceError as error:

        assert error.code == "CONTEXT_LIMIT_EXCEEDED"

        print("Oversized AI request rejected.")
        print("Error code:", error.code)

    else:

        raise AssertionError(
            "Oversized context was accepted."
        )


    # ======================================
    # TEST 8: REAL AI PERFORMANCE
    # ======================================

    print("\n" + "=" * 50)
    print("TEST 8: REAL AI PERFORMANCE")
    print("=" * 50)

    results = []

    for request_number in range(1, 3):

        print(
            f"\nGenerating AI request "
            f"{request_number}..."
        )

        result = analyze_resume(
            sample_resume,
            target_role
        )

        assert result["success"] is True

        metadata = result["metadata"]

        assert metadata["context_budget"][
            "within_budget"
        ] is True

        results.append(result)

        print(json.dumps(result, indent=4))


    # ======================================
    # PERFORMANCE COMPARISON
    # ======================================

    print("\n" + "=" * 50)
    print("PERFORMANCE COMPARISON")
    print("=" * 50)

    for number, result in enumerate(
        results, start=1
    ):

        metadata = result["metadata"]

        print(f"\nRequest {number}")

        print(
            "Response Time:",
            metadata["response_time"],
            "seconds"
        )

        print(
            "Input Tokens:",
            metadata["input_tokens"]
        )

        print(
            "Output Tokens:",
            metadata["output_tokens"]
        )

        print(
            "Total Tokens:",
            metadata["total_tokens"]
        )

        print(
            "Effective Output Speed:",
            metadata[
                "effective_output_tokens_per_second"
            ],
            "tokens/sec"
        )

    print("\n" + "=" * 50)
    print("All 8 optimization stages passed successfully.")
    print("API Cost: Rs. 0")
    print("=" * 50)


if __name__ == "__main__":
    main()
