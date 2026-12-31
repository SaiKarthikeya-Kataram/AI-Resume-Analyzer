
from resume_parser import (
    validate_resume_file,
    process_uploaded_resume,
    ResumeParserError
)

from pdf_extraction_practice import create_sample_pdf

from docx_extraction_practice import (
    create_sample_docx,
    create_fake_docx
)


def test_valid_file(
    test_name,
    filename,
    file_data,
    expected_type
):

    print(f"\n--- {test_name} ---")

    result = validate_resume_file(
        filename,
        file_data
    )

    passed = result == expected_type

    print("Detected format:", result)

    print("PASSED" if passed else "FAILED")

    return passed


def test_invalid_file(
    test_name,
    filename,
    file_data
):

    print(f"\n--- {test_name} ---")

    try:

        validate_resume_file(
            filename,
            file_data
        )

        print("FAILED: Expected a validation error.")

        return False

    except ResumeParserError as error:

        print("PASSED:", error)

        return True


def main():

    results = []

    pdf_data = create_sample_pdf()

    docx_data = create_sample_docx()


    # Test 1: Valid PDF

    results.append(
        test_valid_file(
            "Test 1: Valid PDF",
            "resume.pdf",
            pdf_data,
            "pdf"
        )
    )


    # Test 2: Valid DOCX

    results.append(
        test_valid_file(
            "Test 2: Valid DOCX",
            "resume.docx",
            docx_data,
            "docx"
        )
    )


    # Test 3: Uppercase PDF extension

    results.append(
        test_valid_file(
            "Test 3: Uppercase PDF",
            "resume.PDF",
            pdf_data,
            "pdf"
        )
    )


    # Test 4: Uppercase DOCX extension

    results.append(
        test_valid_file(
            "Test 4: Uppercase DOCX",
            "resume.DOCX",
            docx_data,
            "docx"
        )
    )


    # Test 5: Unsupported extension

    results.append(
        test_invalid_file(
            "Test 5: Unsupported Extension",
            "resume.txt",
            b"Sample resume text"
        )
    )


    # Test 6: Missing extension

    results.append(
        test_invalid_file(
            "Test 6: Missing Extension",
            "resume",
            pdf_data
        )
    )


    # Test 7: Empty filename

    results.append(
        test_invalid_file(
            "Test 7: Empty Filename",
            "",
            pdf_data
        )
    )


    # Test 8: Invalid filename type

    results.append(
        test_invalid_file(
            "Test 8: Invalid Filename Type",
            None,
            pdf_data
        )
    )


    # Test 9: Empty file

    results.append(
        test_invalid_file(
            "Test 9: Empty File",
            "resume.pdf",
            b""
        )
    )


    # Test 10: Incorrect data type

    results.append(
        test_invalid_file(
            "Test 10: Incorrect Data Type",
            "resume.pdf",
            "Not binary data"
        )
    )


    # Test 11: Fake PDF

    results.append(
        test_invalid_file(
            "Test 11: Fake PDF",
            "resume.pdf",
            b"This is not a PDF"
        )
    )


    # Test 12: Fake DOCX

    results.append(
        test_invalid_file(
            "Test 12: Fake DOCX",
            "resume.docx",
            b"This is not a DOCX"
        )
    )


    # Test 13: DOCX renamed as PDF

    results.append(
        test_invalid_file(
            "Test 13: DOCX Renamed as PDF",
            "resume.pdf",
            docx_data
        )
    )


    # Test 14: PDF renamed as DOCX

    results.append(
        test_invalid_file(
            "Test 14: PDF Renamed as DOCX",
            "resume.docx",
            pdf_data
        )
    )


    # Test 15: Ordinary ZIP archive

    results.append(
        test_invalid_file(
            "Test 15: ZIP Renamed as DOCX",
            "resume.docx",
            create_fake_docx()
        )
    )


    # Test 16: Corrupted DOCX archive

    results.append(
        test_invalid_file(
            "Test 16: Corrupted DOCX Archive",
            "resume.docx",
            b"PK\x03\x04invalid-data"
        )
    )


    # Test 17: Complete PDF processing

    print("\n--- Test 17: Complete PDF Processing ---")

    pdf_text = process_uploaded_resume(
        "resume.pdf",
        pdf_data
    )

    passed = all(
        value in pdf_text
        for value in [
            "Sample Candidate",
            "Skills: Python, Flask, SQL",
            "Target Role: AI Engineer"
        ]
    )

    print(pdf_text)

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Test 18: Complete DOCX processing

    print("\n--- Test 18: Complete DOCX Processing ---")

    docx_text = process_uploaded_resume(
        "resume.docx",
        docx_data
    )

    passed = (
        "Sample Candidate" in docx_text
        and "Python | Beginner" in docx_text
        and "AI Resume Analyzer" in docx_text
    )

    print(docx_text)

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Test 19: Fake PDF with correct signature

    print("\n--- Test 19: Corrupted PDF ---")

    try:

        process_uploaded_resume(
            "resume.pdf",
            b"%PDF-1.7\nInvalid PDF content"
        )

        print("FAILED: Expected a parsing error.")

        results.append(False)

    except ResumeParserError as error:

        print("PASSED:", error)

        results.append(True)


    # Final results

    print("\n--- Final Test Results ---")

    print(f"Passed: {sum(results)}/{len(results)}")

    if all(results):

        print("All file validation tests passed.")

    else:

        raise SystemExit(
            "Some file validation tests failed."
        )


if __name__ == "__main__":
    main()
