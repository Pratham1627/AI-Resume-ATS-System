from backend.services.ats_scorer import (
    calculate_ats_score
)

resume_text = """
Education

B.Tech Computer Science

Skills
Python SQL FastAPI

Projects
AI Resume ATS System

Experience
Frontend Intern
"""

result = calculate_ats_score(
    resume_text=resume_text,
    match_percentage=80
)

print(result)