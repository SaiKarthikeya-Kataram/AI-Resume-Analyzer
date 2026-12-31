
from io import BytesIO

import docx
from docx import Document


def main():

    # Task 1: Verify library version

    print("\n--- Task 1: Library Verification ---")

    print("python-docx version:", docx.__version__)


    # Task 2: Create a sample resume

    print("\n--- Task 2: Create Sample Document ---")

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

    document.core_properties.title = "ResumeAI Practice Document"

    document.core_properties.author = "Sample Candidate"


    with BytesIO() as memory_file:

        document.save(memory_file)

        print("Sample DOCX created successfully.")

        print("Document size:", len(memory_file.getvalue()), "bytes")


        # Task 3: Verify ZIP signature

        print("\n--- Task 3: Document Signature ---")

        memory_file.seek(0)

        signature = memory_file.read(4)

        print("Signature:", signature)

        print("Valid ZIP signature:", signature == b"PK\x03\x04")


        # Task 4: Read the document

        print("\n--- Task 4: Read Document ---")

        memory_file.seek(0)

        loaded_document = Document(memory_file)

        print("DOCX opened successfully.")

        print("Total paragraphs:", len(loaded_document.paragraphs))

        print("Total tables:", len(loaded_document.tables))


        # Task 5: Extract paragraphs

        print("\n--- Task 5: Paragraph Extraction ---")

        for paragraph in loaded_document.paragraphs:

            print(paragraph.text)


        # Task 6: Extract table contents

        print("\n--- Task 6: Table Extraction ---")

        for table_number, table in enumerate(
            loaded_document.tables, start=1
        ):

            print(f"Table {table_number}:")

            for row in table.rows:

                row_text = " | ".join(
                    cell.text for cell in row.cells
                )

                print(row_text)


        # Task 7: Read metadata

        print("\n--- Task 7: Document Metadata ---")

        print("Title:", loaded_document.core_properties.title)

        print("Author:", loaded_document.core_properties.author)


        # Task 8: Combine extracted text

        print("\n--- Task 8: Combined Text ---")

        text_parts = []

        for paragraph in loaded_document.paragraphs:

            if paragraph.text.strip():

                text_parts.append(paragraph.text)

        for table in loaded_document.tables:

            for row in table.rows:

                row_text = " | ".join(
                    cell.text for cell in row.cells
                )

                text_parts.append(row_text)

        extracted_text = "\n".join(text_parts)

        print(extracted_text)

        print("\nTotal characters:", len(extracted_text))


    print("\nAll python-docx demonstrations completed.")


if __name__ == "__main__":
    main()
