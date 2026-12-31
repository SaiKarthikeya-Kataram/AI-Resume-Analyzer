
from pathlib import Path

from pdf_extraction_practice import (
    create_sample_pdf,
    create_blank_pdf,
    create_encrypted_pdf
)

from docx_extraction_practice import (
    create_sample_docx,
    create_blank_docx
)

from document_error_practice import (
    create_image_only_pdf,
    create_corrupted_xml_docx
)

from processing_security_practice import (
    create_multi_page_pdf
)


def main():

    output_directory = Path("private_resumes")

    output_directory.mkdir(exist_ok=True)

    samples = {
        "sample_resume.pdf": create_sample_pdf(),

        "sample_resume.docx": create_sample_docx(),

        "blank_resume.pdf": create_blank_pdf(),

        "blank_resume.docx": create_blank_docx(),

        "encrypted_resume.pdf": create_encrypted_pdf(),

        "image_only_resume.pdf": create_image_only_pdf(),

        "corrupted_resume.pdf": (
            b"%PDF-1.7\nInvalid PDF content"
        ),

        "corrupted_resume.docx": (
            create_corrupted_xml_docx()
        ),

        "fake_resume.pdf": b"Not a real PDF",

        "empty_resume.pdf": b"",

        "too_many_pages.pdf": (
            create_multi_page_pdf(21)
        ),

        "unsupported_resume.txt": (
            b"Sample Candidate\nSkills: Python"
        )
    }

    print("--- Resume Integration Test Files ---")

    for filename, file_data in samples.items():

        file_path = output_directory / filename

        file_path.write_bytes(file_data)

        print(
            f"Created: {filename} "
            f"({len(file_data)} bytes)"
        )

    print(
        f"\nTotal files created: {len(samples)}"
    )

    print(
        "Location:",
        output_directory.resolve()
    )

    print(
        "All documents contain synthetic test data."
    )


if __name__ == "__main__":
    main()
