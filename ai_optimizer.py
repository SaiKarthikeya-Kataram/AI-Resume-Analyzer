
import re
import math


# ==========================================
# 1. OPTIMIZE RESUME TEXT
# ==========================================

def optimize_resume_text(resume_text):

    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    text = resume_text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    optimized_lines = []

    for line in text.splitlines():

        # Remove unnecessary horizontal whitespace.
        line = re.sub(r"[ \t]+", " ", line).strip()

        # Remove empty lines.
        if line:
            optimized_lines.append(line)

    return "\n".join(optimized_lines)


# ==========================================
# 2. ESTIMATE TOKEN COUNT
# ==========================================

def estimate_tokens(text):

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text:
        return 0

    # Rough heuristic, not the actual Qwen tokenizer.
    byte_count = len(text.encode("utf-8"))

    return math.ceil(byte_count / 3)


# ==========================================
# 3. CALCULATE CONTEXT BUDGET
# ==========================================

def calculate_context_budget(
    messages,
    context_length=4096,
    max_output_tokens=500,
    safety_margin=256
):

    estimated_input_tokens = sum(
        estimate_tokens(message["content"])
        for message in messages
    )

    reserved_tokens = (
        estimated_input_tokens
        + max_output_tokens
        + safety_margin
    )

    remaining_tokens = (
        context_length - reserved_tokens
    )

    return {
        "estimated_input_tokens": estimated_input_tokens,
        "reserved_output_tokens": max_output_tokens,
        "safety_margin": safety_margin,
        "context_length": context_length,
        "remaining_tokens": remaining_tokens,
        "within_budget": remaining_tokens >= 0
    }


# ==========================================
# 4. CALCULATE TEXT OPTIMIZATION STATISTICS
# ==========================================

def get_optimization_stats(original, optimized):

    original_characters = len(original)
    optimized_characters = len(optimized)

    removed_characters = (
        original_characters - optimized_characters
    )

    reduction_percentage = (
        removed_characters / original_characters * 100
        if original_characters > 0
        else 0
    )

    return {
        "original_characters": original_characters,
        "optimized_characters": optimized_characters,
        "removed_characters": removed_characters,
        "reduction_percentage": round(
            reduction_percentage, 2
        ),
        "original_estimated_tokens": estimate_tokens(
            original
        ),
        "optimized_estimated_tokens": estimate_tokens(
            optimized
        )
    }


# ==========================================
# 5. CALCULATE EFFECTIVE OUTPUT SPEED
# ==========================================

def calculate_output_speed(
    output_tokens,
    response_time
):

    if output_tokens is None:
        return 0.0

    if response_time <= 0:
        return 0.0

    return round(
        output_tokens / response_time,
        2
    )
