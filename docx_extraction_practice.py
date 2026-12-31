
from io import BytesIO
from zipfile import ZipFile

from docx import Document

from resume_parser import (
    extract_docx_text,
    ResumeParserError
)


def create_sample_docx():

    document = Document()

    document.add_heading("Sample Candidate", level=0)

    document.add_heading("Education", level=1)

    document.add_paragraph("B.Tech Computer Science")

    document.add_heading("Technical Skills", level=1)

    table = document.add_table(rows=3, cols=2)

    table.cell(0, 0).text = "Skill"
    table.cell(0, 1).text = "Level"

    table.cell(1, 0).text = "Python"
    table.cell(1, 1).text = "Beginner"

    table.cell(2, 0).text = "SQL"
    table.cell(2, 1).text = "Beginner"

    document.add_heading("Projects", level=1)

    document.add_paragraph("AI Resume Analyzer")

    document.add_paragraph("")

    with BytesIO() as memory_file:

        document.save(memory_file)

        return memory_file.getvalue()


def create_blank_docx():

    document = Document()

    document.add_paragraph("")

    with BytesIO() as memory_file:

        document.save(memory_file)

        return memory_file.getvalue()


def create_table_only_docx():

    document = Document()

    table = document.add_table(rows=2, cols=2)

    table.cell(0, 0).text = "Skill"
    table.cell(0, 1).text = "Level"

    table.cell(1, 0).text = "Flask"
    table.cell(1, 1).text = "Beginner"

    with BytesIO() as memory_file:

        document.save(memory_file)

        return memory_file.getvalue()


def create_fake_docx():

    with BytesIO() as memory_file:

        with ZipFile(memory_file, "w") as zip_file:

            zip_file.writestr(
                "sample.txt",
                "This is not a Word document."
            )

        return memory_file.getvalue()


def test_invalid_docx(test_name, file_data):

    print(f"\n--- {test_name} ---")

    try:

        extract_docx_text(file_data)

        print("FAILED: Expected an extraction error.")

        return False

    except ResumeParserError as error:

        print("PASSED:", error)

        return True


def main():

    results = []

    # Test 1: Valid DOCX

    print("--- Test 1: Valid DOCX ---")

    docx_data = create_sample_docx()

    extracted_text = extract_docx_text(docx_data)

    print(extracted_text)

    expected_text = "\n".join([
        "Sample Candidate",
        "Education",
        "B.Tech Computer Science",
        "Technical Skills",
        "Skill | Level",
        "Python | Beginner",
        "SQL | Beginner",
        "Projects",
        "AI Resume Analyzer"
    ])

    valid_result = extracted_text == expected_text

    print("\nAll expected text extracted:", valid_result)

    print("Return type:", type(extracted_text).__name__)

    results.append(valid_result)


    # Test 2: Document reading order

    print("\n--- Test 2: Document Reading Order ---")

    order_correct = (
        extracted_text.find("Technical Skills")
        < extracted_text.find("Python | Beginner")
        < extracted_text.find("Projects")
    )

    print("Original order preserved:", order_correct)

    results.append(order_correct)


    # Test 3: Table-only document

    print("\n--- Test 3: Table-only DOCX ---")

    table_text = extract_docx_text(
        create_table_only_docx()
    )

    print(table_text)

    table_result = (
        table_text == "Skill | Level\nFlask | Beginner"
    )

    print("Table extraction successful:", table_result)

    results.append(table_result)


    # Test 4: Empty file

    results.append(
        test_invalid_docx(
            "Test 4: Empty File",
            b""
        )
    )


    # Test 5: Blank document

    results.append(
        test_invalid_docx(
            "Test 5: Blank DOCX",
            create_blank_docx()
        )
    )


    # Test 6: Invalid document

    results.append(
        test_invalid_docx(
            "Test 6: Invalid DOCX",
            b"This is not a real Word document"
        )
    )


    # Test 7: ZIP file pretending to be DOCX

    results.append(
        test_invalid_docx(
            "Test 7: Fake DOCX",
            create_fake_docx()
        )
    )


    # Final results

    print("\n--- Final Test Results ---")

    print(f"Passed: {sum(results)}/{len(results)}")

    if all(results):

        print("All DOCX extraction tests passed.")

    else:

        raise SystemExit(
            "Some DOCX extraction tests failed."
        )


if __name__ == "__main__":
    main()
