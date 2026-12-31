
from pathlib import Path
from io import BytesIO
from tempfile import TemporaryDirectory


def main():

    sample_resume = """Name: Sample Candidate
Education: B.Tech CSE
Skills: Python, Flask, SQL
Projects: Resume Analyzer
"""

    with TemporaryDirectory() as temp_dir:

        file_path = Path(temp_dir) / "sample_resume.txt"

        # Task 1: Write text to a file

        print("\n--- Task 1: Write File ---")

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(sample_resume)

        print("Sample resume created successfully.")


        # Task 2: Read the complete file

        print("\n--- Task 2: Read File ---")

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        print(content)
        print("Data type:", type(content))


        # Task 3: Read individual lines

        print("\n--- Task 3: Read Lines ---")

        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        for line in lines:
            print(line.strip())

        print("Total lines:", len(lines))


        # Task 4: Read binary data

        print("\n--- Task 4: Binary Mode ---")

        with open(file_path, "rb") as file:
            binary_content = file.read()

        print(binary_content)
        print("Data type:", type(binary_content))


        # Task 5: File pointer

        print("\n--- Task 5: File Pointer ---")

        with open(file_path, "rb") as file:

            print("Initial position:", file.tell())

            print("First five bytes:", file.read(5))

            print("Current position:", file.tell())

            file.seek(0)

            print("Reset position:", file.tell())


        # Task 6: Encoding and decoding

        print("\n--- Task 6: Encoding and Decoding ---")

        text = "Python, Flask, SQL"

        encoded_text = text.encode("utf-8")
        decoded_text = encoded_text.decode("utf-8")

        print("Original:", text)
        print("Encoded:", encoded_text)
        print("Decoded:", decoded_text)

        print("Text matches:", text == decoded_text)


        # Task 7: In-memory file handling

        print("\n--- Task 7: BytesIO ---")

        with BytesIO(binary_content) as memory_file:

            print("Initial position:", memory_file.tell())

            print("First five bytes:", memory_file.read(5))

            memory_file.seek(0)

            extracted_text = memory_file.read().decode("utf-8")

            print("In-memory content:")
            print(extracted_text)

            print("Text matches:", extracted_text == sample_resume)


        # Task 8: File path information

        print("\n--- Task 8: Pathlib ---")

        print("Filename:", file_path.name)
        print("Stem:", file_path.stem)
        print("Extension:", file_path.suffix)
        print("File exists:", file_path.exists())
        print("Is file:", file_path.is_file())


        # Task 9: Exception handling

        print("\n--- Task 9: Exception Handling ---")

        try:

            missing_file = Path(temp_dir) / "missing_resume.txt"

            with open(missing_file, "r", encoding="utf-8") as file:
                print(file.read())

        except FileNotFoundError:

            print("Error handled: File not found.")


    # Task 10: Automatic cleanup

    print("\n--- Task 10: Temporary File Cleanup ---")

    print("Temporary file exists:", file_path.exists())

    print("\nAll file handling demonstrations completed.")


if __name__ == "__main__":
    main()
