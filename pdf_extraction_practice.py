
from io import BytesIO

from pypdf import PdfWriter
from pypdf.generic import (
    DictionaryObject,
    NameObject,
    DecodedStreamObject
)

from resume_parser import (
    extract_pdf_text,
    ResumeParserError
)


def create_sample_pdf():

    writer = PdfWriter()

    font = DictionaryObject({
        NameObject("/Type"): NameObject("/Font"),
        NameObject("/Subtype"): NameObject("/Type1"),
        NameObject("/BaseFont"): NameObject("/Helvetica")
    })

    pages = [

        [
            "Sample Candidate",
            "Education: B.Tech Computer Science",
            "Skills: Python, Flask, SQL"
        ],

        [
            "Projects: AI Resume Analyzer",
            "Tools: Git and GitHub",
            "Target Role: AI Engineer"
        ]

    ]

    for lines in pages:

        page = writer.add_blank_page(
            width=595,
            height=842
        )

        page[NameObject("/Resources")] = DictionaryObject({
            NameObject("/Font"): DictionaryObject({
                NameObject("/F1"): font
            })
        })

        commands = [
            "BT",
            "/F1 14 Tf",
            "50 780 Td",
            "20 TL"
        ]

        for index, line in enumerate(lines):

            if index > 0:
                commands.append("T*")

            commands.append(f"({line}) Tj")

        commands.append("ET")

        stream = DecodedStreamObject()

        stream.set_data(
            "\n".join(commands).encode("ascii")
        )

        page[NameObject("/Contents")] = stream

    with BytesIO() as memory_file:

        writer.write(memory_file)

        return memory_file.getvalue()


def create_blank_pdf():

    writer = PdfWriter()

    writer.add_blank_page(
        width=595,
        height=842
    )

    with BytesIO() as memory_file:

        writer.write(memory_file)

        return memory_file.getvalue()


def create_encrypted_pdf():

    writer = PdfWriter()

    writer.add_blank_page(
        width=595,
        height=842
    )

    writer.encrypt("sample-password")

    with BytesIO() as memory_file:

        writer.write(memory_file)

        return memory_file.getvalue()


def test_invalid_pdf(test_name, file_data):

    print(f"\n--- {test_name} ---")

    try:

        extract_pdf_text(file_data)

        print("FAILED: Expected an extraction error.")

        return False

    except ResumeParserError as error:

        print("PASSED:", error)

        return True


def main():

    print("--- Test 1: Valid Multi-page PDF ---")

    pdf_data = create_sample_pdf()

    extracted_text = extract_pdf_text(pdf_data)

    print(extracted_text)

    expected_lines = [
        "Sample Candidate",
        "Education: B.Tech Computer Science",
        "Skills: Python, Flask, SQL",
        "Projects: AI Resume Analyzer",
        "Tools: Git and GitHub",
        "Target Role: AI Engineer"
    ]

    valid_result = all(
        line in extracted_text
        for line in expected_lines
    )

    print("\nAll expected text extracted:", valid_result)

    print("Return type:", type(extracted_text).__name__)

    results = [valid_result]

    results.append(
        test_invalid_pdf(
            "Test 2: Empty File",
            b""
        )
    )

    results.append(
        test_invalid_pdf(
            "Test 3: Blank PDF",
            create_blank_pdf()
        )
    )

    results.append(
        test_invalid_pdf(
            "Test 4: Encrypted PDF",
            create_encrypted_pdf()
        )
    )

    results.append(
        test_invalid_pdf(
            "Test 5: Invalid PDF",
            b"This is not a real PDF"
        )
    )

    print("\n--- Final Test Results ---")

    print(f"Passed: {sum(results)}/{len(results)}")

    if all(results):

        print("All PDF extraction tests passed.")

    else:

        raise SystemExit("Some PDF extraction tests failed.")


if __name__ == "__main__":
    main()
