from backend.utils.matching import (
    get_skill_matches,
    calculate_match_percentage
)

resume_skills = [
    "Python",
    "SQL",
    "FastAPI"
]

jd_skills = [
    "Python",
    "Docker",
    "SQL",
    "AWS"
]

result = get_skill_matches(
    resume_skills,
    jd_skills
)

print(result)

score = calculate_match_percentage(
    resume_skills,
    jd_skills
)

print(score)