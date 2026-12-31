
from resume_parser import (
    clean_resume_text,
    extract_pdf_text,
    extract_docx_text,
    process_pasted_text,
    ResumeParserError
)

from pdf_extraction_practice import create_sample_pdf
from docx_extraction_practice import create_sample_docx


def test_valid_text(test_name, input_text, expected_text):

    print(f"\n--- {test_name} ---")

    result = clean_resume_text(input_text)

    passed = result == expected_text

    print("Input:", repr(input_text))
    print("Output:", repr(result))

    print("PASSED" if passed else "FAILED")

    return passed


def test_invalid_text(test_name, input_text):

    print(f"\n--- {test_name} ---")

    try:

        clean_resume_text(input_text)

        print("FAILED: Expected a cleaning error.")

        return False

    except ResumeParserError as error:

        print("PASSED:", error)

        return True


def main():

    results = []

    # Test 1: Extra spaces

    results.append(
        test_valid_text(
            "Test 1: Extra Spaces",
            "   Python     Flask     SQL   ",
            "Python Flask SQL"
        )
    )


    # Test 2: Tabs

    results.append(
        test_valid_text(
            "Test 2: Tabs",
            "Python\t\tFlask\tSQL",
            "Python Flask SQL"
        )
    )


    # Test 3: Windows line endings

    results.append(
        test_valid_text(
            "Test 3: Windows Line Endings",
            "Python\r\nFlask\r\nSQL",
            "Python\nFlask\nSQL"
        )
    )


    # Test 4: Older Mac line endings

    results.append(
        test_valid_text(
            "Test 4: Carriage Returns",
            "Python\rFlask\rSQL",
            "Python\nFlask\nSQL"
        )
    )


    # Test 5: Excessive blank lines

    results.append(
        test_valid_text(
            "Test 5: Excessive Blank Lines",
            "Education\n\n\n\nSkills\n\n\nProjects",
            "Education\n\nSkills\n\nProjects"
        )
    )


    # Test 6: Whitespace around lines

    results.append(
        test_valid_text(
            "Test 6: Line Whitespace",
            "  Education  \n  Skills  \n  Projects  ",
            "Education\nSkills\nProjects"
        )
    )


    # Test 7: Non-breaking spaces

    results.append(
        test_valid_text(
            "Test 7: Non-breaking Spaces",
            "Python\u00a0Flask\u202fSQL",
            "Python Flask SQL"
        )
    )


    # Test 8: Invisible characters

    results.append(
        test_valid_text(
            "Test 8: Invisible Characters",
            "\ufeffPy\u200bthon",
            "Python"
        )
    )


    # Test 9: Control characters

    results.append(
        test_valid_text(
            "Test 9: Control Characters",
            "Py\x00thon\x07 Flask",
            "Python Flask"
        )
    )


    # Test 10: Unicode normalization

    results.append(
        test_valid_text(
            "Test 10: Unicode Normalization",
            "Cafe\u0301",
            "Café"
        )
    )


    # Test 11: Preserve technical skills

    results.append(
        test_valid_text(
            "Test 11: Technical Skills",
            "  C++, C#, .NET, Node.js, Python  ",
            "C++, C#, .NET, Node.js, Python"
        )
    )


    # Test 12: Preserve Unicode languages

    results.append(
        test_valid_text(
            "Test 12: Unicode Languages",
            "  English, తెలుగు, हिंदी  ",
            "English, తెలుగు, हिंदी"
        )
    )


    # Test 13: Preserve contact information

    contact = (
        "sample@example.com\n"
        "https://github.com/sample-user\n"
        "Graduation: 2027"
    )

    results.append(
        test_valid_text(
            "Test 13: Contact Information",
            contact,
            contact
        )
    )


    # Test 14: Empty input

    results.append(
        test_invalid_text(
            "Test 14: Empty Input",
            ""
        )
    )


    # Test 15: Whitespace-only input

    results.append(
        test_invalid_text(
            "Test 15: Whitespace Only",
            "   \n\t   "
        )
    )


    # Test 16: Invisible characters only

    results.append(
        test_invalid_text(
            "Test 16: Invisible Characters Only",
            "\ufeff\u200b\x00"
        )
    )


    # Test 17: Incorrect data type

    results.append(
        test_invalid_text(
            "Test 17: Incorrect Data Type",
            None
        )
    )


    # Test 18: Repeated cleaning

    print("\n--- Test 18: Repeated Cleaning ---")

    first_result = clean_resume_text(
        "  Python    Flask\n\n\nSQL  "
    )

    second_result = clean_resume_text(first_result)

    passed = first_result == second_result

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Test 19: PDF extraction and cleaning

    print("\n--- Test 19: PDF Cleaning ---")

    pdf_text = extract_pdf_text(
        create_sample_pdf()
    )

    cleaned_pdf = clean_resume_text(pdf_text)

    passed = all(
        value in cleaned_pdf
        for value in [
            "Sample Candidate",
            "Skills: Python, Flask, SQL",
            "Target Role: AI Engineer"
        ]
    )

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Test 20: DOCX extraction and cleaning

    print("\n--- Test 20: DOCX Cleaning ---")

    docx_text = extract_docx_text(
        create_sample_docx()
    )

    cleaned_docx = clean_resume_text(docx_text)

    passed = (
        "Python | Beginner" in cleaned_docx
        and "AI Resume Analyzer" in cleaned_docx
        and cleaned_docx.index("Python | Beginner")
        < cleaned_docx.index("Projects")
    )

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Test 21: Pasted text and cleaning

    print("\n--- Test 21: Pasted Text Cleaning ---")

    pasted_text = process_pasted_text(
        "   Skills:    Python, Flask, SQL   "
    )

    cleaned_pasted = clean_resume_text(pasted_text)

    passed = (
        cleaned_pasted == "Skills: Python, Flask, SQL"
    )

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Final results

    print("\n--- Final Test Results ---")

    print(f"Passed: {sum(results)}/{len(results)}")

    if all(results):

        print("All text cleaning tests passed.")

    else:

        raise SystemExit(
            "Some text cleaning tests failed."
        )


if __name__ == "__main__":
    main()
