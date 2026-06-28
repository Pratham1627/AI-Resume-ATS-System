from backend.services.jd_matcher import (
    compare_resume_to_jd
)

resume_text = """
Python
FastAPI
SQL
GitHub
"""

jd_text = """
Python
Docker
AWS
SQL
"""

result = compare_resume_to_jd(
    resume_text,
    jd_text
)

print(result)