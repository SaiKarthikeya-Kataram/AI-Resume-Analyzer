
import json

from unittest.mock import Mock, patch

from ai_retry import (
    calculate_retry_delay,
    execute_with_retry,
    validate_retry_config
)

from ai_service import (
    AIServiceError,
    ResumeAnalysis,
    build_messages,
    get_retry_config,
    should_retry_ai_error,
    request_ai_with_retry,
    analyze_resume
)


sample_resume = """
Education: B.Tech Computer Science
Skills: Python, Flask, SQL, Git
Project: AI-Powered Resume Analyzer
"""

target_role = "AI Engineer"


def temporary_error():

    return AIServiceError(
        "Local AI server unavailable.",
        "AI_CONNECTION_ERROR",
        status_code=503,
        retryable=True
    )


def run_retry(operation, sleep_mock, max_retries=2):

    return execute_with_retry(
        operation=operation,
        error_type=AIServiceError,
        should_retry=should_retry_ai_error,
        max_retries=max_retries,
        initial_delay=2,
        max_delay=8,
        sleep_function=sleep_mock
    )


def main():

    print("=" * 50)
    print("AI TIMEOUT AND RETRY TESTS")
    print("=" * 50)

    # TEST 1: Retry configuration
    config = get_retry_config()

    assert config["max_retries"] == 2
    assert config["initial_delay"] == 2
    assert config["max_delay"] == 8

    print("PASS 1: Retry configuration")


    # TEST 2: Exponential backoff
    assert calculate_retry_delay(1) == 2
    assert calculate_retry_delay(2) == 4
    assert calculate_retry_delay(3) == 8
    assert calculate_retry_delay(4) == 8

    print("PASS 2: Exponential backoff")


    # TEST 3: First attempt succeeds
    operation = Mock(return_value="Success")
    sleep_mock = Mock()

    result = run_retry(operation, sleep_mock)

    assert result["attempts"] == 1
    assert result["retries"] == 0
    assert operation.call_count == 1

    sleep_mock.assert_not_called()

    print("PASS 3: First attempt success")


    # TEST 4: First retry succeeds
    operation = Mock(
        side_effect=[
            temporary_error(),
            "Success"
        ]
    )

    sleep_mock = Mock()

    result = run_retry(operation, sleep_mock)

    assert result["attempts"] == 2
    assert result["retries"] == 1

    sleep_mock.assert_called_once_with(2)

    print("PASS 4: First retry success")


    # TEST 5: Second retry succeeds
    operation = Mock(
        side_effect=[
            temporary_error(),
            temporary_error(),
            "Success"
        ]
    )

    sleep_mock = Mock()

    result = run_retry(operation, sleep_mock)

    assert result["attempts"] == 3
    assert result["retries"] == 2

    delays = [
        call.args[0]
        for call in sleep_mock.call_args_list
    ]

    assert delays == [2, 4]

    print("PASS 5: Second retry success")


    # TEST 6: Retry limit exhausted
    operation = Mock(
        side_effect=temporary_error()
    )

    sleep_mock = Mock()

    try:

        run_retry(operation, sleep_mock)

    except AIServiceError as error:

        assert error.code == "AI_CONNECTION_ERROR"
        assert operation.call_count == 3
        assert sleep_mock.call_count == 2

    else:

        raise AssertionError(
            "Expected retry exhaustion."
        )

    print("PASS 6: Retry limit enforced")


    # TEST 7: Permanent error is not retried
    operation = Mock(
        side_effect=AIServiceError(
            "Model unavailable.",
            "MODEL_NOT_FOUND",
            status_code=503,
            retryable=False
        )
    )

    sleep_mock = Mock()

    try:

        run_retry(operation, sleep_mock)

    except AIServiceError as error:

        assert error.code == "MODEL_NOT_FOUND"
        assert operation.call_count == 1

        sleep_mock.assert_not_called()

    else:

        raise AssertionError(
            "Permanent error was accepted."
        )

    print("PASS 7: Permanent error not retried")


    # TEST 8: Timeout is not automatically retried
    operation = Mock(
        side_effect=AIServiceError(
            "AI request timed out.",
            "AI_TIMEOUT",
            status_code=504,
            retryable=True
        )
    )

    sleep_mock = Mock()

    try:

        run_retry(operation, sleep_mock)

    except AIServiceError as error:

        assert error.code == "AI_TIMEOUT"
        assert operation.call_count == 1

        sleep_mock.assert_not_called()

    else:

        raise AssertionError(
            "Timeout was accepted."
        )

    print("PASS 8: Timeout not retried")


    # TEST 9: Retries disabled
    operation = Mock(
        side_effect=temporary_error()
    )

    sleep_mock = Mock()

    try:

        run_retry(
            operation,
            sleep_mock,
            max_retries=0
        )

    except AIServiceError:

        assert operation.call_count == 1

        sleep_mock.assert_not_called()

    else:

        raise AssertionError(
            "Expected request failure."
        )

    print("PASS 9: Retries disabled")


    # TEST 10: Invalid retry configuration
    invalid_configs = [
        (-1, 2, 8),
        (10, 2, 8),
        (2, 0, 8),
        (2, 5, 2),
        (2, float("nan"), 8)
    ]

    for settings in invalid_configs:

        try:

            validate_retry_config(*settings)

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Invalid configuration accepted."
            )

    print("PASS 10: Invalid configurations rejected")


    # TEST 11: Invalid environment configuration
    with patch.dict(
        "os.environ",
        {"OLLAMA_MAX_RETRIES": "invalid"}
    ):

        try:

            get_retry_config()

        except AIServiceError as error:

            assert (
                error.code
                == "INVALID_RETRY_CONFIGURATION"
            )

        else:

            raise AssertionError(
                "Invalid environment value accepted."
            )

    print("PASS 11: Invalid environment rejected")


    # TEST 12: AI service retry integration
    mock_client = Mock()

    messages = build_messages(
        sample_resume,
        target_role
    )

    schema = ResumeAnalysis.model_json_schema()

    with patch(
        "ai_service.request_ai_response",
        side_effect=[
            temporary_error(),
            "Successful AI response"
        ]
    ) as mock_request:

        with patch(
            "ai_service.execute_with_retry",
            side_effect=lambda **kwargs: (
                execute_with_retry(
                    **kwargs,
                    sleep_function=Mock()
                )
            )
        ):

            result = request_ai_with_retry(
                mock_client,
                messages,
                schema
            )

            assert result["attempts"] == 2
            assert result["retries"] == 1
            assert mock_request.call_count == 2

    print("PASS 12: AI service retry integration")


    # TEST 13: Retry policy verification
    for code in [
        "AI_CONNECTION_ERROR",
        "AI_RATE_LIMIT",
        "AI_SERVER_ERROR"
    ]:

        error = AIServiceError(
            "Temporary failure.",
            code,
            retryable=True
        )

        assert should_retry_ai_error(error)

    for code in [
        "AI_TIMEOUT",
        "AI_NETWORK_ERROR",
        "MODEL_NOT_FOUND",
        "INVALID_AI_RESPONSE"
    ]:

        error = AIServiceError(
            "Request failed.",
            code,
            retryable=True
        )

        assert not should_retry_ai_error(error)

    assert not should_retry_ai_error(
        AIServiceError(
            "Permanent server error.",
            "AI_SERVER_ERROR",
            retryable=False
        )
    )

    print("PASS 13: Retry policy verified")


    # TEST 14: Real AI request
    print("\n" + "=" * 50)
    print("TEST 14: REAL AI REQUEST")
    print("=" * 50)

    result = analyze_resume(
        sample_resume,
        target_role
    )

    assert result["success"] is True

    metadata = result["metadata"]

    assert 1 <= metadata["attempts"] <= 3

    assert (
        metadata["retries"]
        == metadata["attempts"] - 1
    )

    assert metadata["api_cost"] == 0

    print(json.dumps(result, indent=4))

    print("\n" + "=" * 50)
    print("All 14 timeout and retry tests passed.")
    print("API Cost: Rs. 0")
    print("=" * 50)


if __name__ == "__main__":
    main()
