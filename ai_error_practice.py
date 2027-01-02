
import json
import httpx

from unittest.mock import Mock, patch
from types import SimpleNamespace

from ollama import ResponseError, RequestError

from ai_service import (
    AIServiceError,
    ResumeAnalysis,
    request_ai_response,
    analyze_resume,
    build_messages
)


sample_resume = """
Education: B.Tech Computer Science
Skills: Python, Flask, SQL, Git
Project: AI-Powered Resume Analyzer
"""

target_role = "AI Engineer"

messages = build_messages(
    sample_resume,
    target_role
)

schema = ResumeAnalysis.model_json_schema()


# ==========================================
# REUSABLE ERROR TEST FUNCTION
# ==========================================

def test_request_error(
    name,
    simulated_error,
    expected_code,
    expected_status,
    expected_retryable
):

    mock_client = Mock()

    mock_client.chat.side_effect = simulated_error

    try:

        request_ai_response(
            mock_client,
            messages,
            schema
        )

    except AIServiceError as error:

        assert error.code == expected_code
        assert error.status_code == expected_status
        assert error.retryable == expected_retryable

        # Raw technical details must not be exposed.
        assert "PRIVATE_TEST_DETAILS" not in str(error)

        print(f"PASS: {name}")
        print(f"  Code: {error.code}")
        print(f"  Status: {error.status_code}")
        print(f"  Retryable: {error.retryable}")

    else:

        raise AssertionError(
            f"{name}: Expected an AIServiceError."
        )


# ==========================================
# RESPONSE VALIDATION TEST FUNCTION
# ==========================================

def test_invalid_response(
    name,
    response,
    expected_code
):

    with patch(
        "ai_service.request_ai_response",
        return_value=response
    ):

        try:

            analyze_resume(
                sample_resume,
                target_role
            )

        except AIServiceError as error:

            assert error.code == expected_code
            assert error.status_code == 502

            print(f"PASS: {name}")
            print(f"  Code: {error.code}")

        else:

            raise AssertionError(
                f"{name}: Invalid response accepted."
            )


def main():

    print("=" * 50)
    print("AI API ERROR HANDLING TESTS")
    print("=" * 50)

    # TEST 1: Connection error
    test_request_error(
        "Connection error",
        ConnectionError("PRIVATE_TEST_DETAILS"),
        "AI_CONNECTION_ERROR",
        503,
        True
    )

    # TEST 2: HTTPX connection error
    test_request_error(
        "HTTPX connection error",
        httpx.ConnectError("PRIVATE_TEST_DETAILS"),
        "AI_CONNECTION_ERROR",
        503,
        True
    )

    # TEST 3: Timeout
    test_request_error(
        "Timeout error",
        httpx.ReadTimeout("PRIVATE_TEST_DETAILS"),
        "AI_TIMEOUT",
        504,
        True
    )

    # TEST 4: Model unavailable
    test_request_error(
        "Model not found",
        ResponseError("PRIVATE_TEST_DETAILS", 404),
        "MODEL_NOT_FOUND",
        503,
        False
    )

    # TEST 5: Bad request
    test_request_error(
        "Bad request",
        ResponseError("PRIVATE_TEST_DETAILS", 400),
        "AI_BAD_REQUEST",
        502,
        False
    )

    # TEST 6: Access denied
    test_request_error(
        "Access denied",
        ResponseError("PRIVATE_TEST_DETAILS", 403),
        "AI_ACCESS_DENIED",
        502,
        False
    )

    # TEST 7: Rate limit
    test_request_error(
        "Rate limit",
        ResponseError("PRIVATE_TEST_DETAILS", 429),
        "AI_RATE_LIMIT",
        503,
        True
    )

    # TEST 8: Internal server error
    test_request_error(
        "Internal server error",
        ResponseError("PRIVATE_TEST_DETAILS", 500),
        "AI_SERVER_ERROR",
        503,
        False
    )

    # TEST 9: Temporary server failure
    test_request_error(
        "Service unavailable",
        ResponseError("PRIVATE_TEST_DETAILS", 503),
        "AI_SERVER_ERROR",
        503,
        True
    )

    # TEST 10: Request construction failure
    test_request_error(
        "Request error",
        RequestError("PRIVATE_TEST_DETAILS"),
        "AI_REQUEST_ERROR",
        500,
        False
    )

    # TEST 11: Network communication error
    test_request_error(
        "Network error",
        httpx.ReadError("PRIVATE_TEST_DETAILS"),
        "AI_NETWORK_ERROR",
        503,
        True
    )

    # TEST 12: Unreadable response
    test_request_error(
        "Unreadable response",
        ValueError("PRIVATE_TEST_DETAILS"),
        "INVALID_AI_RESPONSE",
        502,
        False
    )

    # TEST 13: Incomplete response
    test_invalid_response(
        "Incomplete AI response",
        SimpleNamespace(
            done=True,
            done_reason="length",
            message=SimpleNamespace(
                content="Incomplete JSON"
            )
        ),
        "INCOMPLETE_RESPONSE"
    )

    # TEST 14: Empty response
    test_invalid_response(
        "Empty AI response",
        SimpleNamespace(
            done=True,
            done_reason="stop",
            message=SimpleNamespace(content="")
        ),
        "EMPTY_AI_RESPONSE"
    )

    # TEST 15: Invalid JSON
    test_invalid_response(
        "Invalid JSON response",
        SimpleNamespace(
            done=True,
            done_reason="stop",
            message=SimpleNamespace(
                content="This is not JSON."
            )
        ),
        "INVALID_AI_RESPONSE"
    )

    # TEST 16: Invalid configuration
    with patch(
        "ai_service.AI_PROVIDER",
        "unsupported"
    ):

        try:

            analyze_resume(
                sample_resume,
                target_role
            )

        except AIServiceError as error:

            assert error.code == "INVALID_PROVIDER"
            assert error.status_code == 500

            print("PASS: Invalid configuration")

        else:

            raise AssertionError(
                "Invalid configuration accepted."
            )

    # TEST 17: Invalid user input
    try:

        analyze_resume("", target_role)

    except AIServiceError as error:

        assert error.code == "EMPTY_RESUME"
        assert error.status_code == 400

        print("PASS: Invalid user input")

    else:

        raise AssertionError(
            "Empty resume accepted."
        )

    # TEST 18: Real AI service request
    print("\n" + "=" * 50)
    print("TEST 18: REAL AI SERVICE REQUEST")
    print("=" * 50)

    result = analyze_resume(
        sample_resume,
        target_role
    )

    assert result["success"] is True

    print(json.dumps(result, indent=4))

    print("\n" + "=" * 50)
    print("All 18 AI error handling tests passed.")
    print("API Cost: Rs. 0")
    print("=" * 50)


if __name__ == "__main__":
    main()
