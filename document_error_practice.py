
from io import BytesIO
from zipfile import ZipFile

from pypdf import PdfWriter
from pypdf.generic import (
    DictionaryObject,
    NameObject,
    DecodedStreamObject,
    NumberObject
)

from resume_parser import (
    ResumeParserError,
    process_uploaded_resume,
    process_pasted_resume,
    extract_pdf_text,
    extract_docx_text
)

from pdf_extraction_practice import (
    create_sample_pdf,
    create_blank_pdf,
    create_encrypted_pdf
)

from docx_extraction_practice import (
    create_sample_docx,
    create_blank_docx,
    create_fake_docx
)


def create_zero_page_pdf():

    writer = PdfWriter()

    with BytesIO() as memory_file:

        writer.write(memory_file)

        return memory_file.getvalue()


def create_image_only_pdf():

    writer = PdfWriter()

    page = writer.add_blank_page(
        width=595,
        height=842
    )

    image = DecodedStreamObject()

    image.set_data(bytes([0, 255, 255, 0]))

    image.update({
        NameObject("/Type"): NameObject("/XObject"),
        NameObject("/Subtype"): NameObject("/Image"),
        NameObject("/Width"): NumberObject(2),
        NameObject("/Height"): NumberObject(2),
        NameObject("/ColorSpace"): NameObject("/DeviceGray"),
        NameObject("/BitsPerComponent"): NumberObject(8)
    })

    page[NameObject("/Resources")] = DictionaryObject({
        NameObject("/XObject"): DictionaryObject({
            NameObject("/Im0"): image
        })
    })

    content = DecodedStreamObject()

    content.set_data(
        b"q 200 0 0 200 50 500 cm /Im0 Do Q"
    )

    page[NameObject("/Contents")] = content

    with BytesIO() as memory_file:

        writer.write(memory_file)

        return memory_file.getvalue()


def create_corrupted_xml_docx():

    original_data = create_sample_docx()

    with BytesIO(original_data) as source:

        with ZipFile(source) as original:

            with BytesIO() as destination:

                with ZipFile(destination, "w") as modified:

                    for item in original.infolist():

                        data = original.read(item.filename)

                        if item.filename == "word/document.xml":

                            data = b"<invalid-unclosed-xml>"

                        modified.writestr(item, data)

                return destination.getvalue()


def test_error(
    test_name,
    function,
    arguments,
    expected_code
):

    print(f"\n--- {test_name} ---")

    try:

        function(*arguments)

        print("FAILED: Expected ResumeParserError.")

        return False

    except ResumeParserError as error:

        print("Message:", str(error))

        print("Expected code:", expected_code)

        print("Actual code:", error.code)

        passed = error.code == expected_code

        print("PASSED" if passed else "FAILED")

        return passed


def main():

    results = []

    # Error classification tests

    cases = [

        (
            "Empty PDF",
            process_uploaded_resume,
            ("resume.pdf", b""),
            "EMPTY_FILE"
        ),

        (
            "Empty DOCX",
            process_uploaded_resume,
            ("resume.docx", b""),
            "EMPTY_FILE"
        ),

        (
            "Blank PDF",
            process_uploaded_resume,
            ("resume.pdf", create_blank_pdf()),
            "NO_READABLE_TEXT"
        ),

        (
            "Zero-page PDF",
            process_uploaded_resume,
            ("resume.pdf", create_zero_page_pdf()),
            "NO_READABLE_TEXT"
        ),

        (
            "Image-only PDF",
            process_uploaded_resume,
            ("resume.pdf", create_image_only_pdf()),
            "NO_READABLE_TEXT"
        ),

        (
            "Encrypted PDF",
            process_uploaded_resume,
            ("resume.pdf", create_encrypted_pdf()),
            "ENCRYPTED_DOCUMENT"
        ),

        (
            "Corrupted PDF",
            process_uploaded_resume,
            ("resume.pdf", b"%PDF-1.7\nBroken data"),
            "CORRUPTED_DOCUMENT"
        ),

        (
            "Blank DOCX",
            process_uploaded_resume,
            ("resume.docx", create_blank_docx()),
            "NO_READABLE_TEXT"
        ),

        (
            "Fake PDF",
            process_uploaded_resume,
            ("resume.pdf", b"Not a PDF"),
            "INVALID_SIGNATURE"
        ),

        (
            "Fake DOCX",
            process_uploaded_resume,
            ("resume.docx", create_fake_docx()),
            "INVALID_STRUCTURE"
        ),

        (
            "Corrupted DOCX archive",
            process_uploaded_resume,
            ("resume.docx", b"PK\x03\x04broken"),
            "CORRUPTED_DOCUMENT"
        ),

        (
            "Corrupted DOCX XML",
            process_uploaded_resume,
            ("resume.docx", create_corrupted_xml_docx()),
            "CORRUPTED_DOCUMENT"
        ),

        (
            "Legacy or encrypted Office signature",
            process_uploaded_resume,
            (
                "resume.docx",
                b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
            ),
            "UNSUPPORTED_FORMAT"
        ),

        (
            "Unsupported extension",
            process_uploaded_resume,
            ("resume.txt", b"Python Flask SQL"),
            "UNSUPPORTED_FORMAT"
        ),

        (
            "Invalid filename",
            process_uploaded_resume,
            ("", create_sample_pdf()),
            "INVALID_FILENAME"
        ),

        (
            "Invalid PDF data type",
            extract_pdf_text,
            (None,),
            "INVALID_INPUT"
        ),

        (
            "Invalid DOCX data type",
            extract_docx_text,
            (12345,),
            "INVALID_INPUT"
        ),

        (
            "Empty pasted resume",
            process_pasted_resume,
            ("",),
            "EMPTY_TEXT"
        ),

        (
            "Invisible-only pasted resume",
            process_pasted_resume,
            ("\ufeff\u200b\x00",),
            "NO_READABLE_TEXT"
        ),

        (
            "Invalid pasted resume type",
            process_pasted_resume,
            (None,),
            "INVALID_INPUT"
        )

    ]

    for index, case in enumerate(cases, start=1):

        name, function, arguments, code = case

        results.append(
            test_error(
                f"Test {index}: {name}",
                function,
                arguments,
                code
            )
        )


    # Test 21: Valid PDF regression

    print("\n--- Test 21: Valid PDF ---")

    pdf_text = process_uploaded_resume(
        "resume.pdf",
        create_sample_pdf()
    )

    passed = "Sample Candidate" in pdf_text

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Test 22: Valid DOCX regression

    print("\n--- Test 22: Valid DOCX ---")

    docx_text = process_uploaded_resume(
        "resume.docx",
        create_sample_docx()
    )

    passed = "Python | Beginner" in docx_text

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Test 23: Valid pasted resume

    print("\n--- Test 23: Valid Pasted Resume ---")

    pasted_text = process_pasted_resume(
        "   Skills:    Python, Flask, SQL   "
    )

    passed = (
        pasted_text == "Skills: Python, Flask, SQL"
    )

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Test 24: Exception compatibility

    print("\n--- Test 24: Exception Compatibility ---")

    error = ResumeParserError("Sample error")

    passed = (
        str(error) == "Sample error"
        and error.code == "PROCESSING_ERROR"
        and isinstance(error, Exception)
    )

    print("PASSED" if passed else "FAILED")

    results.append(passed)


    # Final results

    print("\n--- Final Test Results ---")

    print(f"Passed: {sum(results)}/{len(results)}")

    if all(results):

        print("All document error handling tests passed.")

    else:

        raise SystemExit(
            "Some document error handling tests failed."
        )


if __name__ == "__main__":
    main()
