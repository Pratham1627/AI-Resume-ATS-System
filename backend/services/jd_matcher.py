from backend.services.skill_extractor import extract_skills

from backend.utils.matching import (
    get_skill_matches,
    calculate_match_percentage
)


def compare_resume_to_jd(
    resume_text: str,
    jd_text: str
) -> dict:
    """
    Compare resume text against job description text.
    """

    resume_skills = extract_skills(
        resume_text
    )
    
    if not jd_text.strip():
        return {
            "resume_skills": resume_skills,
            "jd_skills": [],
            "matched_skills": [],
            "missing_skills": [],
            "match_percentage": 0.0
        }

    jd_skills = extract_skills(
        jd_text
    )

    match_result = get_skill_matches(
        resume_skills,
        jd_skills
    )

    match_percentage = calculate_match_percentage(
        resume_skills,
        jd_skills
    )
    
    print("=" * 80)
    print("RESUME SKILLS")
    print(resume_skills)

    print()

    print("JD SKILLS")
    print(jd_skills)

    print()

    print("MATCHED")
    print(match_result["matched_skills"])

    print()

    print("MISSING")
    print(match_result["missing_skills"])

    print()

    print("MATCH %")
    print(match_percentage)

    print("=" * 80)

    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": match_result[
            "matched_skills"
        ],
        "missing_skills": match_result[
            "missing_skills"
        ],
        "match_percentage": match_percentage
    }