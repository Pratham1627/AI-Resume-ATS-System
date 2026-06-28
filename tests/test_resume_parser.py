from backend.services.resume_parser import parse_resume

with open("tests/sample_resume.pdf", "rb") as file:
    file_data = file.read()

text = parse_resume(file_data, "pdf")

print(text[:500])