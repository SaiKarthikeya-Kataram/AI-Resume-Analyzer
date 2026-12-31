
import unittest

from resume_parser import (
    ResumeParserError,
    extract_pdf_text,
    extract_docx_text,
    process_pasted_text,
    clean_resume_text,
    process_uploaded_resume,
    process_pasted_resume,
    MAX_FILE_SIZE,
    MAX_RESUME_CHARACTERS
)

from pdf_extraction_practice import (
    create_sample_pdf,
    create_blank_pdf,
    create_encrypted_pdf
)

from docx_extraction_practice import (
    create_sample_docx,
    create_blank_docx,
    create_table_only_docx,
    create_fake_docx
)

from document_error_practice import (
    create_image_only_pdf,
    create_corrupted_xml_docx
)

from processing_security_practice import (
    create_multi_page_pdf
)


class TestResumeParser(unittest.TestCase):

    # PDF EXTRACTION TESTS

    def test_valid_pdf(self):

        text = extract_pdf_text(
            create_sample_pdf()
        )

        self.assertIsInstance(text, str)

        self.assertIn("Sample Candidate", text)


    def test_pdf_multiple_pages(self):

        text = extract_pdf_text(
            create_sample_pdf()
        )

        self.assertIn("Skills: Python, Flask, SQL", text)

        self.assertIn("Target Role: AI Engineer", text)


    def test_empty_pdf(self):

        with self.assertRaises(ResumeParserError):

            extract_pdf_text(b"")


    def test_blank_pdf(self):

        with self.assertRaises(ResumeParserError):

            extract_pdf_text(create_blank_pdf())


    def test_encrypted_pdf(self):

        with self.assertRaises(ResumeParserError):

            extract_pdf_text(create_encrypted_pdf())


    def test_invalid_pdf(self):

        with self.assertRaises(ResumeParserError):

            extract_pdf_text(b"Invalid PDF")


    def test_image_only_pdf(self):

        with self.assertRaises(ResumeParserError):

            extract_pdf_text(create_image_only_pdf())


    # DOCX EXTRACTION TESTS

    def test_valid_docx(self):

        text = extract_docx_text(
            create_sample_docx()
        )

        self.assertIsInstance(text, str)

        self.assertIn("Sample Candidate", text)


    def test_docx_paragraphs(self):

        text = extract_docx_text(
            create_sample_docx()
        )

        self.assertIn(
            "B.Tech Computer Science",
            text
        )


    def test_docx_tables(self):

        text = extract_docx_text(
            create_sample_docx()
        )

        self.assertIn("Python | Beginner", text)

        self.assertIn("SQL | Beginner", text)


    def test_docx_content_order(self):

        text = extract_docx_text(
            create_sample_docx()
        )

        self.assertLess(
            text.index("Technical Skills"),
            text.index("Python | Beginner")
        )

        self.assertLess(
            text.index("Python | Beginner"),
            text.index("Projects")
        )


    def test_table_only_docx(self):

        text = extract_docx_text(
            create_table_only_docx()
        )

        self.assertIn("Flask | Beginner", text)


    def test_empty_docx(self):

        with self.assertRaises(ResumeParserError):

            extract_docx_text(b"")


    def test_blank_docx(self):

        with self.assertRaises(ResumeParserError):

            extract_docx_text(create_blank_docx())


    def test_invalid_docx(self):

        with self.assertRaises(ResumeParserError):

            extract_docx_text(b"Invalid DOCX")


    def test_fake_zip_docx(self):

        with self.assertRaises(ResumeParserError):

            extract_docx_text(create_fake_docx())


    def test_corrupted_docx(self):

        with self.assertRaises(ResumeParserError):

            extract_docx_text(
                create_corrupted_xml_docx()
            )


    # PASTED TEXT TESTS

    def test_valid_pasted_text(self):

        result = process_pasted_text("Python Flask")

        self.assertEqual(result, "Python Flask")


    def test_pasted_text_outer_spaces(self):

        result = process_pasted_text("  Python  ")

        self.assertEqual(result, "Python")


    def test_pasted_multiline_text(self):

        result = process_pasted_text("Python\nFlask")

        self.assertEqual(result, "Python\nFlask")


    def test_empty_pasted_text(self):

        with self.assertRaises(ResumeParserError):

            process_pasted_text("")


    def test_whitespace_pasted_text(self):

        with self.assertRaises(ResumeParserError):

            process_pasted_text(" \n\t ")


    def test_none_pasted_text(self):

        with self.assertRaises(ResumeParserError):

            process_pasted_text(None)


    def test_numeric_pasted_text(self):

        with self.assertRaises(ResumeParserError):

            process_pasted_text(12345)


    def test_bytes_pasted_text(self):

        with self.assertRaises(ResumeParserError):

            process_pasted_text(b"Python")


    # TEXT CLEANING TESTS

    def test_extra_spaces(self):

        self.assertEqual(
            clean_resume_text("Python    Flask"),
            "Python Flask"
        )


    def test_tabs(self):

        self.assertEqual(
            clean_resume_text("Python\tFlask"),
            "Python Flask"
        )


    def test_windows_line_endings(self):

        self.assertEqual(
            clean_resume_text("Python\r\nFlask"),
            "Python\nFlask"
        )


    def test_carriage_return(self):

        self.assertEqual(
            clean_resume_text("Python\rFlask"),
            "Python\nFlask"
        )


    def test_excessive_blank_lines(self):

        self.assertEqual(
            clean_resume_text("Python\n\n\n\nFlask"),
            "Python\n\nFlask"
        )


    def test_nonbreaking_spaces(self):

        self.assertEqual(
            clean_resume_text("Python\u00a0Flask"),
            "Python Flask"
        )


    def test_invisible_characters(self):

        self.assertEqual(
            clean_resume_text("\ufeffPy\u200bthon"),
            "Python"
        )


    def test_control_characters(self):

        self.assertEqual(
            clean_resume_text("Py\x00thon\x07"),
            "Python"
        )


    def test_unicode_normalization(self):

        self.assertEqual(
            clean_resume_text("Cafe\u0301"),
            "Café"
        )


    def test_preserve_technical_skills(self):

        text = "C++ C# .NET Node.js Python"

        self.assertEqual(
            clean_resume_text(text),
            text
        )


    def test_preserve_multiple_languages(self):

        text = "English తెలుగు हिंदी"

        self.assertEqual(
            clean_resume_text(text),
            text
        )


    def test_preserve_contact_information(self):

        text = (
            "sample@example.com "
            "https://github.com/sample-user"
        )

        self.assertEqual(
            clean_resume_text(text),
            text
        )


    def test_cleaning_idempotence(self):

        text = "  Python   Flask\n\n\nSQL  "

        cleaned = clean_resume_text(text)

        self.assertEqual(
            clean_resume_text(cleaned),
            cleaned
        )


    def test_empty_cleaned_text(self):

        with self.assertRaises(ResumeParserError):

            clean_resume_text("\ufeff\u200b")


    # COMPLETE PROCESSING PIPELINE TESTS

    def test_process_uploaded_pdf(self):

        text = process_uploaded_resume(
            "resume.pdf",
            create_sample_pdf()
        )

        self.assertIn("Sample Candidate", text)

        self.assertIn("AI Engineer", text)


    def test_process_uploaded_docx(self):

        text = process_uploaded_resume(
            "resume.docx",
            create_sample_docx()
        )

        self.assertIn("Sample Candidate", text)

        self.assertIn("Python | Beginner", text)


    def test_process_pasted_resume(self):

        text = process_pasted_resume(
            "  Skills:    Python\tSQL  "
        )

        self.assertEqual(text, "Skills: Python SQL")


    def test_uppercase_pdf_extension(self):

        text = process_uploaded_resume(
            "RESUME.PDF",
            create_sample_pdf()
        )

        self.assertIn("Sample Candidate", text)


    def test_uppercase_docx_extension(self):

        text = process_uploaded_resume(
            "RESUME.DOCX",
            create_sample_docx()
        )

        self.assertIn("Sample Candidate", text)


    def test_unsupported_extension(self):

        with self.assertRaises(ResumeParserError):

            process_uploaded_resume(
                "resume.txt",
                b"Python"
            )


    def test_invalid_pdf_signature(self):

        with self.assertRaises(ResumeParserError) as error:

            process_uploaded_resume(
                "resume.pdf",
                b"Not a PDF"
            )

        self.assertEqual(
            error.exception.code,
            "INVALID_SIGNATURE"
        )


    def test_invalid_docx_signature(self):

        with self.assertRaises(ResumeParserError):

            process_uploaded_resume(
                "resume.docx",
                b"Not a DOCX"
            )


    def test_mismatched_document_type(self):

        with self.assertRaises(ResumeParserError):

            process_uploaded_resume(
                "resume.pdf",
                create_sample_docx()
            )


    def test_empty_uploaded_file(self):

        with self.assertRaises(ResumeParserError):

            process_uploaded_resume(
                "resume.pdf",
                b""
            )


    # RESOURCE LIMIT TESTS

    def test_file_size_limit(self):

        with self.assertRaises(ResumeParserError) as error:

            process_uploaded_resume(
                "resume.pdf",
                b"%PDF-" + b"A" * MAX_FILE_SIZE
            )

        self.assertEqual(
            error.exception.code,
            "FILE_TOO_LARGE"
        )


    def test_pdf_page_limit(self):

        with self.assertRaises(ResumeParserError):

            process_uploaded_resume(
                "resume.pdf",
                create_multi_page_pdf(21)
            )


    def test_pasted_text_at_limit(self):

        text = "A" * MAX_RESUME_CHARACTERS

        result = process_pasted_resume(text)

        self.assertEqual(
            len(result),
            MAX_RESUME_CHARACTERS
        )


    def test_pasted_text_above_limit(self):

        with self.assertRaises(ResumeParserError):

            process_pasted_resume(
                "A" * (MAX_RESUME_CHARACTERS + 1)
            )


    def test_structured_parser_error(self):

        with self.assertRaises(ResumeParserError) as error:

            process_uploaded_resume(
                "resume.txt",
                b"Python"
            )

        self.assertEqual(
            error.exception.code,
            "UNSUPPORTED_FORMAT"
        )

        self.assertTrue(str(error.exception))


if __name__ == "__main__":

    unittest.main()
