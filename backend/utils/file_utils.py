import logging

from pathlib import Path

from backend.core.config import (
    MAX_FILE_SIZE_BYTES,
    SUPPORTED_EXTENSIONS
)

# Logging
logger = logging.getLogger("ats_resume_analyzer")
logger.setLevel(logging.INFO)


class ATSBaseError(Exception):
    pass


class FileUploadError(ATSBaseError):
    pass


class FileParsingError(ATSBaseError):
    pass


def validate_file_extension(filename: str) -> bool:
    """Validate that the uploaded file has a supported extension."""

    extension = Path(filename).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise FileUploadError(
            f"Unsupported file type: {extension}"
        )

    return True


def validate_file_size(file_size: int) -> bool:
    """Validate that the uploaded file size is within the allowed limit."""

    if file_size > MAX_FILE_SIZE_BYTES:
        raise FileUploadError(
            f"File size exceeds {MAX_FILE_SIZE_BYTES // (1024 * 1024)} MB"
        )

    return True


def log_info(message: str):
    logger.info(message)


def log_warning(message: str):
    logger.warning(message)


def log_error(message: str):
    logger.error(message)