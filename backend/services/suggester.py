from typing import List


def generate_suggestions(
    ats_score: float,
    missing_skills: List[str]
) -> List[str]:
    """
    Generate ATS improvement suggestions.
    """

    suggestions = []

    # Skill-based suggestions
    for skill in missing_skills:
        suggestions.append(
            f"Consider adding {skill} to your resume if you have experience with it."
        )

    # Score-based suggestions
    if ats_score < 50:
        suggestions.append(
            "Your ATS score is very low. Align your resume more closely with the job description."
        )

    elif ats_score < 70:
        suggestions.append(
            "Your ATS score is moderate. Improve skill coverage and resume completeness."
        )

    elif ats_score < 85:
        suggestions.append(
            "Good ATS score. Address the missing skills to improve further."
        )

    else:
        suggestions.append(
            "Excellent ATS score. Your resume is well aligned with the job description."
        )

    return suggestions