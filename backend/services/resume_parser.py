import io

import pdfplumber
from docx import Document

from backend.utils.file_utils import (
    FileParsingError,
    log_error,
    log_info,
)

def extract_text_from_pdf(file_data: bytes) -> str:
    """Extract text from a PDF resume."""
    try:
        text = ""

        with pdfplumber.open(io.BytesIO(file_data)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        if not text.strip():
            raise FileParsingError(
                "No text could be extracted from PDF."
            )
            
        log_info(
            f"Extracted {len(text)} characters from PDF"
        )       

        return text.strip()

    except Exception as e:
        log_error(str(e))
        raise FileParsingError(
            "Failed to extract text from PDF."
        )


def extract_text_from_docx(file_data: bytes) -> str:
    """Extract text from a DOCX resume."""
    try:
        doc = Document(io.BytesIO(file_data))

        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
            if paragraph.text.strip()
        )

        if not text.strip():
            raise FileParsingError(
                "No text could be extracted from DOCX."
            )
            
        log_info(
            f"Extracted {len(text)} characters from PDF"
        )    
        return text.strip()

    except Exception as e:
        log_error(str(e))
        raise FileParsingError(
            f"Failed to extract text from PDF: {e}"
        ) from e
        
def parse_resume(
    file_data: bytes,
    file_type: str
) -> str:
    """Parse a resume file and return extracted text."""
    
    file_type = file_type.lower()

    log_info(f"Parsing {file_type} file")

    if file_type == "pdf":
        return extract_text_from_pdf(file_data)

    if file_type == "docx":
        return extract_text_from_docx(file_data)

    raise FileParsingError(
        f"Unsupported file type: {file_type}"
    )