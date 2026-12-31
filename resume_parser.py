
import re
import unicodedata

from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, BadZipFile

from pypdf import PdfReader
from pypdf.errors import PyPdfError

from docx import Document
from docx.text.paragraph import Paragraph
from docx.table import Table
from docx.opc.exceptions import PackageNotFoundError
from lxml.etree import XMLSyntaxError


# SECURITY CONFIGURATION

ALLOWED_EXTENSIONS = {".pdf", ".docx"}

MAX_FILE_SIZE = 5 * 1024 * 1024

MAX_PDF_PAGES = 20

MAX_RESUME_CHARACTERS = 50_000

MAX_DOCX_UNCOMPRESSED_SIZE = 25 * 1024 * 1024

MAX_DOCX_ENTRIES = 500

MAX_DOCX_ENTRY_SIZE = 10 * 1024 * 1024


# CUSTOM EXCEPTION

class ResumeParserError(Exception):
    """Raised when a resume cannot be processed."""

    def __init__(
        self,
        message: str,
        code: str = "PROCESSING_ERROR"
    ):

        super().__init__(message)

        self.code = code


# FILE SIZE VALIDATION

def validate_file_size(file_data: bytes) -> None:

    if not isinstance(file_data, bytes):

        raise ResumeParserError(
            "Uploaded file data must be bytes.",
            "INVALID_INPUT"
        )

    if len(file_data) > MAX_FILE_SIZE:

        raise ResumeParserError(
            "The uploaded file must not exceed 5 MiB.",
            "FILE_TOO_LARGE"
        )


# TEXT LENGTH VALIDATION

def validate_text_length(resume_text: str) -> None:

    if not isinstance(resume_text, str):

        raise ResumeParserError(
            "Resume text must be a string.",
            "INVALID_INPUT"
        )

    if len(resume_text) > MAX_RESUME_CHARACTERS:

        raise ResumeParserError(
            "Resume text must not exceed 50,000 characters.",
            "TEXT_TOO_LONG"
        )


# DOCX ARCHIVE SECURITY

def validate_docx_archive(file_data: bytes) -> None:

    try:

        with BytesIO(file_data) as memory_file:

            with ZipFile(memory_file) as archive:

                entries = archive.infolist()

                if len(entries) > MAX_DOCX_ENTRIES:

                    raise ResumeParserError(
                        "The DOCX contains too many internal files.",
                        "TOO_MANY_ARCHIVE_ENTRIES"
                    )

                total_uncompressed_size = 0

                archive_files = set()

                for item in entries:

                    if item.filename in archive_files:

                        raise ResumeParserError(
                            "The DOCX contains duplicate internal files.",
                            "INVALID_STRUCTURE"
                        )

                    archive_files.add(item.filename)

                    if item.flag_bits & 0x1:

                        raise ResumeParserError(
                            "Encrypted DOCX archives are not supported.",
                            "ENCRYPTED_DOCUMENT"
                        )

                    if item.file_size > MAX_DOCX_ENTRY_SIZE:

                        raise ResumeParserError(
                            "An internal DOCX file exceeds the size limit.",
                            "ARCHIVE_ENTRY_TOO_LARGE"
                        )

                    total_uncompressed_size += item.file_size

                    if (
                        total_uncompressed_size
                        > MAX_DOCX_UNCOMPRESSED_SIZE
                    ):

                        raise ResumeParserError(
                            "The expanded DOCX exceeds the size limit.",
                            "ARCHIVE_TOO_LARGE"
                        )

                required_files = {
                    "[Content_Types].xml",
                    "_rels/.rels",
                    "word/document.xml"
                }

                if not required_files.issubset(
                    archive_files
                ):

                    raise ResumeParserError(
                        "The file is not a valid DOCX document.",
                        "INVALID_STRUCTURE"
                    )

    except (BadZipFile, OSError, ValueError) as error:

        raise ResumeParserError(
            "The DOCX archive is corrupted or invalid.",
            "CORRUPTED_DOCUMENT"
        ) from error


# FILE VALIDATION

def validate_resume_file(
    filename: str,
    file_data: bytes
) -> str:

    if not isinstance(filename, str) or not filename.strip():

        raise ResumeParserError(
            "A valid filename is required.",
            "INVALID_FILENAME"
        )

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:

        raise ResumeParserError(
            "Only PDF and DOCX files are allowed.",
            "UNSUPPORTED_FORMAT"
        )

    validate_file_size(file_data)

    if not file_data:

        raise ResumeParserError(
            "The uploaded file is empty.",
            "EMPTY_FILE"
        )

    if extension == ".pdf":

        if not file_data.startswith(b"%PDF-"):

            raise ResumeParserError(
                "The file does not contain a valid PDF signature.",
                "INVALID_SIGNATURE"
            )

        return "pdf"

    if file_data.startswith(
        b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
    ):

        raise ResumeParserError(
            "This may be an encrypted or legacy Word document. "
            "Please save it as an unencrypted DOCX file.",
            "UNSUPPORTED_FORMAT"
        )

    if not file_data.startswith(b"PK\x03\x04"):

        raise ResumeParserError(
            "The file does not contain a valid DOCX signature.",
            "INVALID_SIGNATURE"
        )

    validate_docx_archive(file_data)

    return "docx"


# PDF TEXT EXTRACTION

def extract_pdf_text(file_data: bytes) -> str:

    validate_file_size(file_data)

    if not file_data:

        raise ResumeParserError(
            "The uploaded PDF is empty.",
            "EMPTY_FILE"
        )

    try:

        with BytesIO(file_data) as memory_file:

            reader = PdfReader(memory_file)

            if reader.is_encrypted:

                raise ResumeParserError(
                    "Encrypted PDFs are not supported.",
                    "ENCRYPTED_DOCUMENT"
                )

            page_count = len(reader.pages)

            if page_count == 0:

                raise ResumeParserError(
                    "The PDF contains no pages.",
                    "NO_READABLE_TEXT"
                )

            if page_count > MAX_PDF_PAGES:

                raise ResumeParserError(
                    "The PDF must not exceed 20 pages.",
                    "TOO_MANY_PAGES"
                )

            text_parts = []

            total_characters = 0

            for page in reader.pages:

                page_text = page.extract_text() or ""

                page_text = page_text.strip()

                if page_text:

                    if text_parts:
                        total_characters += 1

                    total_characters += len(page_text)

                    if total_characters > MAX_RESUME_CHARACTERS:

                        raise ResumeParserError(
                            "Extracted resume text exceeds the character limit.",
                            "TEXT_TOO_LONG"
                        )

                    text_parts.append(page_text)

            extracted_text = "\n".join(text_parts)

            if not extracted_text.strip():

                raise ResumeParserError(
                    "No readable text found in the PDF. "
                    "The document may be scanned or blank.",
                    "NO_READABLE_TEXT"
                )

            return extracted_text

    except (
        PyPdfError,
        ValueError,
        OSError,
        TypeError,
        KeyError,
        IndexError,
        NotImplementedError
    ) as error:

        raise ResumeParserError(
            "Unable to read the PDF. "
            "The document may be corrupted or invalid.",
            "CORRUPTED_DOCUMENT"
        ) from error


# DOCX TEXT EXTRACTION

def extract_docx_text(file_data: bytes) -> str:

    validate_file_size(file_data)

    if not file_data:

        raise ResumeParserError(
            "The uploaded DOCX file is empty.",
            "EMPTY_FILE"
        )

    validate_docx_archive(file_data)

    try:

        with BytesIO(file_data) as memory_file:

            document = Document(memory_file)

            text_parts = []

            total_characters = 0

            def append_text(text):

                nonlocal total_characters

                if not text:
                    return

                if text_parts:
                    total_characters += 1

                total_characters += len(text)

                if total_characters > MAX_RESUME_CHARACTERS:

                    raise ResumeParserError(
                        "Extracted resume text exceeds the character limit.",
                        "TEXT_TOO_LONG"
                    )

                text_parts.append(text)

            for block in document.iter_inner_content():

                if isinstance(block, Paragraph):

                    append_text(block.text.strip())

                elif isinstance(block, Table):

                    for row in block.rows:

                        cell_texts = [
                            cell.text.strip()
                            for cell in row.cells
                        ]

                        if any(cell_texts):

                            append_text(
                                " | ".join(cell_texts)
                            )

            extracted_text = "\n".join(text_parts)

            if not extracted_text.strip():

                raise ResumeParserError(
                    "No readable text found in the DOCX file.",
                    "NO_READABLE_TEXT"
                )

            return extracted_text

    except (
        PackageNotFoundError,
        BadZipFile,
        XMLSyntaxError,
        ValueError,
        OSError,
        KeyError,
        TypeError,
        IndexError,
        RuntimeError,
        NotImplementedError
    ) as error:

        raise ResumeParserError(
            "Unable to read the DOCX file. "
            "The document may be corrupted or invalid.",
            "CORRUPTED_DOCUMENT"
        ) from error


# MANUALLY PASTED RESUME TEXT

def process_pasted_text(resume_text: str) -> str:

    validate_text_length(resume_text)

    cleaned_text = resume_text.strip()

    if not cleaned_text:

        raise ResumeParserError(
            "Please enter your resume text.",
            "EMPTY_TEXT"
        )

    return cleaned_text


# TEXT CLEANING AND NORMALIZATION

def clean_resume_text(resume_text: str) -> str:

    validate_text_length(resume_text)

    text = unicodedata.normalize("NFC", resume_text)

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = text.replace("\u00a0", " ")
    text = text.replace("\u202f", " ")

    text = text.replace("\ufeff", "")
    text = text.replace("\u200b", "")

    text = re.sub(
        r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]",
        "",
        text
    )

    text = re.sub(r"[ \t]+", " ", text)

    lines = [
        line.strip()
        for line in text.split("\n")
    ]

    text = "\n".join(lines)

    text = re.sub(r"\n{3,}", "\n\n", text)

    text = text.strip()

    if not text:

        raise ResumeParserError(
            "No readable resume text remains after cleaning.",
            "NO_READABLE_TEXT"
        )

    validate_text_length(text)

    return text


# COMPLETE UPLOADED RESUME PROCESSING

def process_uploaded_resume(
    filename: str,
    file_data: bytes
) -> str:

    file_type = validate_resume_file(
        filename,
        file_data
    )

    if file_type == "pdf":

        extracted_text = extract_pdf_text(file_data)

    else:

        extracted_text = extract_docx_text(file_data)

    return clean_resume_text(extracted_text)


# COMPLETE PASTED RESUME PROCESSING

def process_pasted_resume(resume_text: str) -> str:

    validated_text = process_pasted_text(resume_text)

    return clean_resume_text(validated_text)
