from backend.utils.file_utils import (
    validate_file_extension,
    validate_file_size
)

validate_file_extension("resume.pdf")
validate_file_extension("resume.docx")

validate_file_size(1024)

print("file_utils working")