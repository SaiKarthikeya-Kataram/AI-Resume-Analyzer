
import time
import math


# ==========================================
# 1. RETRY CONFIGURATION VALIDATION
# ==========================================

def validate_retry_config(
    max_retries,
    initial_delay,
    max_delay
):

    if type(max_retries) is not int:
        raise ValueError(
            "Maximum retries must be an integer."
        )

    if not 0 <= max_retries <= 3:
        raise ValueError(
            "Maximum retries must be between 0 and 3."
        )

    if (
        not math.isfinite(initial_delay)
        or initial_delay <= 0
    ):
        raise ValueError(
            "Initial retry delay must be positive."
        )

    if (
        not math.isfinite(max_delay)
        or max_delay < initial_delay
        or max_delay > 30
    ):
        raise ValueError(
            "Invalid maximum retry delay."
        )


# ==========================================
# 2. EXPONENTIAL BACKOFF
# ==========================================

def calculate_retry_delay(
    retry_number,
    initial_delay=2,
    max_delay=8
):

    if retry_number < 1:
        raise ValueError(
            "Retry number must be at least 1."
        )

    delay = initial_delay * (
        2 ** (retry_number - 1)
    )

    return min(delay, max_delay)


# ==========================================
# 3. REUSABLE RETRY FUNCTION
# ==========================================

def execute_with_retry(
    operation,
    error_type,
    should_retry,
    max_retries=2,
    initial_delay=2,
    max_delay=8,
    sleep_function=time.sleep
):

    validate_retry_config(
        max_retries,
        initial_delay,
        max_delay
    )

    total_attempts = max_retries + 1

    for attempt in range(1, total_attempts + 1):

        try:

            result = operation()

            return {
                "result": result,
                "attempts": attempt,
                "retries": attempt - 1
            }

        except error_type as error:

            if not should_retry(error):
                raise

            if attempt >= total_attempts:
                raise

            delay = calculate_retry_delay(
                retry_number=attempt,
                initial_delay=initial_delay,
                max_delay=max_delay
            )

            sleep_function(delay)
