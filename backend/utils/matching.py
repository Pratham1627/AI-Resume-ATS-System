from typing import List, Dict
from backend.data.skill_aliases import SKILL_ALIASES

def normalize_skill(skill: str) -> str:

    skill = skill.lower().strip()

    return SKILL_ALIASES.get(
        skill,
        skill
    )

def get_skill_matches(
    resume_skills: List[str],
    jd_skills: List[str]
) -> Dict:

    resume_set = {
        normalize_skill(skill)
        for skill in resume_skills
    }

    jd_set = {
        normalize_skill(skill)
        for skill in jd_skills
    }

    matched_skills = sorted(
        list(resume_set & jd_set)
    )

    missing_skills = sorted(
        list(jd_set - resume_set)
    )

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }


def calculate_match_percentage(
    resume_skills: List[str],
    jd_skills: List[str]
) -> float:

    if not jd_skills:
        return 0.0

    matches = len(
        set(normalize_skill(skill) for skill in resume_skills)
        &
        set(normalize_skill(skill) for skill in jd_skills)
    )

    return round(
        (matches / len(jd_skills)) * 100,
        2
    )