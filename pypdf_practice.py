
from io import BytesIO

import pypdf
from pypdf import PdfReader, PdfWriter


def main():

    # Task 1: Verify library version

    print("\n--- Task 1: Library Verification ---")

    print("pypdf version:", pypdf.__version__)


    # Task 2: Create a sample PDF in memory

    print("\n--- Task 2: Create Sample PDF ---")

    writer = PdfWriter()

    writer.add_blank_page(width=595, height=842)
    writer.add_blank_page(width=595, height=842)

    writer.add_metadata({
        "/Title": "ResumeAI Practice Document",
        "/Author": "Sample Candidate"
    })

    with BytesIO() as memory_file:

        writer.write(memory_file)

        print("Sample PDF created successfully.")

        print("PDF size:", len(memory_file.getvalue()), "bytes")


        # Task 3: Verify PDF signature

        print("\n--- Task 3: PDF Signature ---")

        memory_file.seek(0)

        signature = memory_file.read(5)

        print("Signature:", signature)

        print("Valid PDF signature:", signature == b"%PDF-")


        # Task 4: Read the PDF

        print("\n--- Task 4: Read PDF ---")

        memory_file.seek(0)

        reader = PdfReader(memory_file)

        print("PDF opened successfully.")

        print("Total pages:", len(reader.pages))


        # Task 5: Check encryption

        print("\n--- Task 5: Encryption Check ---")

        print("Is encrypted:", reader.is_encrypted)


        # Task 6: Read metadata

        print("\n--- Task 6: Metadata ---")

        metadata = reader.metadata

        print("Title:", metadata.title)
        print("Author:", metadata.author)


        # Task 7: Extract text from all pages

        print("\n--- Task 7: Text Extraction ---")

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            print(f"Page {page_number}: {text!r}")


        # Task 8: Verify empty text handling

        print("\n--- Task 8: Empty Text Check ---")

        extracted_text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

        if not extracted_text.strip():

            print("No readable text found.")

        else:

            print(extracted_text)


    print("\nAll pypdf demonstrations completed.")


if __name__ == "__main__":
    main()
