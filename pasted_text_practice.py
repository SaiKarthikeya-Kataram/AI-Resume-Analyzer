
from resume_parser import (
    process_pasted_text,
    ResumeParserError
)


def test_valid_text(test_name, input_text, expected_text):

    print(f"\n--- {test_name} ---")

    result = process_pasted_text(input_text)

    passed = result == expected_text

    print("Processed text:", repr(result))

    print("Return type:", type(result).__name__)

    print("PASSED" if passed else "FAILED")

    return passed


def test_invalid_text(test_name, input_text):

    print(f"\n--- {test_name} ---")

    try:

        process_pasted_text(input_text)

        print("FAILED: Expected a validation error.")

        return False

    except ResumeParserError as error:

        print("PASSED:", error)

        return True


def main():

    results = []

    # Test 1: Valid resume

    results.append(
        test_valid_text(
            "Test 1: Valid Resume",
            "Skills: Python, Flask, SQL",
            "Skills: Python, Flask, SQL"
        )
    )


    # Test 2: Leading and trailing spaces

    results.append(
        test_valid_text(
            "Test 2: Extra Spaces",
            "   Python, Flask, SQL   ",
            "Python, Flask, SQL"
        )
    )


    # Test 3: Multi-line resume

    resume = (
        "Sample Candidate\n"
        "Education: B.Tech CSE\n"
        "Skills: Python, Flask, SQL\n"
        "Projects: AI Resume Analyzer"
    )

    results.append(
        test_valid_text(
            "Test 3: Multi-line Resume",
            resume,
            resume
        )
    )


    # Test 4: Tabs and newlines

    results.append(
        test_valid_text(
            "Test 4: Outer Tabs and Newlines",
            "\n\tPython, SQL\t\n",
            "Python, SQL"
        )
    )


    # Test 5: Unicode text

    results.append(
        test_valid_text(
            "Test 5: Unicode Text",
            "  Skills: Python • SQL • తెలుగు  ",
            "Skills: Python • SQL • తెలుగు"
        )
    )


    # Test 6: Empty string

    results.append(
        test_invalid_text(
            "Test 6: Empty String",
            ""
        )
    )


    # Test 7: Whitespace only

    results.append(
        test_invalid_text(
            "Test 7: Whitespace Only",
            "   \n\t   "
        )
    )


    # Test 8: None value

    results.append(
        test_invalid_text(
            "Test 8: None Value",
            None
        )
    )


    # Test 9: Integer value

    results.append(
        test_invalid_text(
            "Test 9: Integer Value",
            12345
        )
    )


    # Test 10: Bytes input

    results.append(
        test_invalid_text(
            "Test 10: Bytes Input",
            b"Python, Flask, SQL"
        )
    )


    print("\n--- Final Test Results ---")

    print(f"Passed: {sum(results)}/{len(results)}")

    if all(results):

        print("All pasted resume text tests passed.")

    else:

        raise SystemExit(
            "Some pasted resume text tests failed."
        )


if __name__ == "__main__":
    main()
