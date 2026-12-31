
from io import BytesIO
from zipfile import ZipFile
from unittest.mock import patch

from pypdf import PdfWriter
from docx import Document

import resume_parser as parser

from pdf_extraction_practice import create_sample_pdf

from docx_extraction_practice import create_sample_docx


def create_multi_page_pdf(page_count):

    writer = PdfWriter()

    for _ in range(page_count):

        writer.add_blank_page(
            width=595,
            height=842
        )

    with BytesIO() as memory_file:

        writer.write(memory_file)

        return memory_file.getvalue()


def create_text_docx(text):

    document = Document()

    document.add_paragraph(text)

    with BytesIO() as memory_file:

        document.save(memory_file)

        return memory_file.getvalue()


def create_test_archive():

    with BytesIO() as memory_file:

        with ZipFile(memory_file, "w") as archive:

            archive.writestr(
                "[Content_Types].xml",
                "A" * 100
            )

            archive.writestr(
                "_rels/.rels",
                "B" * 100
            )

            archive.writestr(
                "word/document.xml",
                "C" * 100
            )

        return memory_file.getvalue()


def test_error(
    test_name,
    function,
    arguments,
    expected_code
):

    print(f"\n--- {test_name} ---")

    try:

        function(*arguments)

        print("FAILED: Expected a security error.")

        return False

    except parser.ResumeParserError as error:

        passed = error.code == expected_code

        print("Message:", str(error))

        print("Expected code:", expected_code)

        print("Actual code:", error.code)

        print("PASSED" if passed else "FAILED")

        return passed


def test_success(test_name, condition):

    print(f"\n--- {test_name} ---")

    print("PASSED" if condition else "FAILED")

    return condition


def main():

    results = []

    pdf_data = create_sample_pdf()

    docx_data = create_sample_docx()

    archive_data = create_test_archive()


    # Test 1: Valid PDF

    results.append(
        test_success(
            "Test 1: Valid PDF",
            "Sample Candidate" in
            parser.process_uploaded_resume(
                "resume.pdf",
                pdf_data
            )
        )
    )


    # Test 2: Valid DOCX

    results.append(
        test_success(
            "Test 2: Valid DOCX",
            "Python | Beginner" in
            parser.process_uploaded_resume(
                "resume.docx",
                docx_data
            )
        )
    )


    # Test 3: Valid pasted text

    results.append(
        test_success(
            "Test 3: Valid Pasted Text",
            parser.process_pasted_resume(
                "  Python    Flask  "
            ) == "Python Flask"
        )
    )


    # Test 4: File size boundary

    with patch.object(parser, "MAX_FILE_SIZE", 100):

        result = parser.validate_file_size(
            b"A" * 100
        )

        results.append(
            test_success(
                "Test 4: Exact File Size Limit",
                result is None
            )
        )


    # Test 5: File exceeds size limit

    with patch.object(parser, "MAX_FILE_SIZE", 100):

        results.append(
            test_error(
                "Test 5: Oversized File",
                parser.validate_file_size,
                (b"A" * 101,),
                "FILE_TOO_LARGE"
            )
        )


    # Test 6: Oversized PDF processing

    with patch.object(parser, "MAX_FILE_SIZE", 10):

        results.append(
            test_error(
                "Test 6: Oversized PDF",
                parser.process_uploaded_resume,
                ("resume.pdf", pdf_data),
                "FILE_TOO_LARGE"
            )
        )


    # Test 7: Oversized DOCX processing

    with patch.object(parser, "MAX_FILE_SIZE", 10):

        results.append(
            test_error(
                "Test 7: Oversized DOCX",
                parser.process_uploaded_resume,
                ("resume.docx", docx_data),
                "FILE_TOO_LARGE"
            )
        )


    # Test 8: Direct PDF extraction size limit

    with patch.object(parser, "MAX_FILE_SIZE", 10):

        results.append(
            test_error(
                "Test 8: Direct PDF Size Protection",
                parser.extract_pdf_text,
                (pdf_data,),
                "FILE_TOO_LARGE"
            )
        )


    # Test 9: Direct DOCX extraction size limit

    with patch.object(parser, "MAX_FILE_SIZE", 10):

        results.append(
            test_error(
                "Test 9: Direct DOCX Size Protection",
                parser.extract_docx_text,
                (docx_data,),
                "FILE_TOO_LARGE"
            )
        )


    # Test 10: Too many PDF pages

    results.append(
        test_error(
            "Test 10: Excessive PDF Pages",
            parser.process_uploaded_resume,
            (
                "resume.pdf",
                create_multi_page_pdf(21)
            ),
            "TOO_MANY_PAGES"
        )
    )


    # Test 11: Exact PDF page limit

    with patch.object(parser, "MAX_PDF_PAGES", 2):

        text = parser.extract_pdf_text(pdf_data)

        results.append(
            test_success(
                "Test 11: Exact PDF Page Limit",
                "Target Role: AI Engineer" in text
            )
        )


    # Test 12: Excessive pasted text

    results.append(
        test_error(
            "Test 12: Excessive Pasted Text",
            parser.process_pasted_resume,
            ("A" * 50_001,),
            "TEXT_TOO_LONG"
        )
    )


    # Test 13: Exact text length limit

    results.append(
        test_success(
            "Test 13: Exact Text Length Limit",
            len(
                parser.process_pasted_resume(
                    "A" * 50_000
                )
            ) == 50_000
        )
    )


    # Test 14: Excessive extracted PDF text

    with patch.object(
        parser,
        "MAX_RESUME_CHARACTERS",
        20
    ):

        results.append(
            test_error(
                "Test 14: Excessive PDF Text",
                parser.extract_pdf_text,
                (pdf_data,),
                "TEXT_TOO_LONG"
            )
        )


    # Test 15: Excessive extracted DOCX text

    long_docx = create_text_docx("A" * 101)

    with patch.object(
        parser,
        "MAX_RESUME_CHARACTERS",
        100
    ):

        results.append(
            test_error(
                "Test 15: Excessive DOCX Text",
                parser.extract_docx_text,
                (long_docx,),
                "TEXT_TOO_LONG"
            )
        )


    # Test 16: Too many ZIP entries

    with patch.object(
        parser,
        "MAX_DOCX_ENTRIES",
        2
    ):

        results.append(
            test_error(
                "Test 16: Excessive Archive Entries",
                parser.validate_docx_archive,
                (archive_data,),
                "TOO_MANY_ARCHIVE_ENTRIES"
            )
        )


    # Test 17: Oversized individual ZIP entry

    with patch.object(
        parser,
        "MAX_DOCX_ENTRY_SIZE",
        99
    ):

        results.append(
            test_error(
                "Test 17: Oversized Archive Entry",
                parser.validate_docx_archive,
                (archive_data,),
                "ARCHIVE_ENTRY_TOO_LARGE"
            )
        )


    # Test 18: Oversized expanded archive

    with patch.object(
        parser,
        "MAX_DOCX_UNCOMPRESSED_SIZE",
        299
    ):

        results.append(
            test_error(
                "Test 18: Excessive Expanded Size",
                parser.validate_docx_archive,
                (archive_data,),
                "ARCHIVE_TOO_LARGE"
            )
        )


    # Test 19: Exact archive limits

    with (
        patch.object(parser, "MAX_DOCX_ENTRIES", 3),
        patch.object(parser, "MAX_DOCX_ENTRY_SIZE", 100),
        patch.object(
            parser,
            "MAX_DOCX_UNCOMPRESSED_SIZE",
            300
        )
    ):

        result = parser.validate_docx_archive(
            archive_data
        )

        results.append(
            test_success(
                "Test 19: Exact Archive Limits",
                result is None
            )
        )


    # Test 20: Cleaning function size protection

    results.append(
        test_error(
            "Test 20: Oversized Cleaning Input",
            parser.clean_resume_text,
            ("A" * 50_001,),
            "TEXT_TOO_LONG"
        )
    )


    # Test 21: Security configuration restored

    results.append(
        test_success(
            "Test 21: Original Limits Restored",
            parser.MAX_FILE_SIZE == 5 * 1024 * 1024
            and parser.MAX_PDF_PAGES == 20
            and parser.MAX_RESUME_CHARACTERS == 50_000
            and parser.MAX_DOCX_ENTRIES == 500
            and parser.MAX_DOCX_ENTRY_SIZE
            == 10 * 1024 * 1024
            and parser.MAX_DOCX_UNCOMPRESSED_SIZE
            == 25 * 1024 * 1024
        )
    )


    # Test 22: Valid document after security failures

    results.append(
        test_success(
            "Test 22: Recovery After Rejections",
            "Sample Candidate" in
            parser.process_uploaded_resume(
                "resume.pdf",
                pdf_data
            )
            and "Python | Beginner" in
            parser.process_uploaded_resume(
                "resume.docx",
                docx_data
            )
        )
    )


    print("\n--- Final Test Results ---")

    print(f"Passed: {sum(results)}/{len(results)}")

    if all(results):

        print("All processing security tests passed.")

    else:

        raise SystemExit(
            "Some processing security tests failed."
        )


if __name__ == "__main__":
    main()
