from typing import Dict
from backend.core.config import ATS_WEIGHTS


def calculate_length_score(
    resume_text: str
) -> float:
    """
    Calculate score based on resume length.
    """

    word_count = len(
        resume_text.split()
    )

    if word_count > 600:
        return 100

    if word_count >= 300:
        return 80

    return 40


def calculate_completeness_score(
    resume_text: str
) -> float:
    """
    Check whether important sections exist.
    """

    text = resume_text.lower()

    sections = [
        "education",
        "skills",
        "projects",
        "experience"
    ]

    found = 0

    for section in sections:
        if section in text:
            found += 1

    return (found / len(sections)) * 100


def calculate_ats_score(
    resume_text: str,
    match_percentage: float,
    action_verb_score: float,
    structure_score: float,
    has_job_description: bool
) -> dict:
    """
    Calculate final ATS score.
    """

    length_score = calculate_length_score(
        resume_text
    )

    completeness_score = (
        calculate_completeness_score(
            resume_text
        )
    )

    if has_job_description:

        # Resume + JD Mode

        final_score = round(

            (
                match_percentage
                * ATS_WEIGHTS["skill_match"]
            )

            +

            (
                completeness_score
                * ATS_WEIGHTS["completeness"]
            )

            +

            (
                length_score
                * ATS_WEIGHTS["length"]
            )

            +

            (
                action_verb_score
                * ATS_WEIGHTS["action_verbs"]
            )

            +

            (
                structure_score
                * ATS_WEIGHTS["structure"]
            ),

            2

        )

    else:

        # Resume Only Mode

        final_score = round(

            (
                completeness_score * 0.30
            )

            +

            (
                length_score * 0.15
            )

            +

            (
                action_verb_score * 0.20
            )

            +

            (
                structure_score * 0.35
            ),

            2

        )

    return {
        "ats_score": final_score,
        "skill_match_score": match_percentage,
        "completeness_score": completeness_score,
        "length_score": length_score,
        "action_verb_score": action_verb_score,
        "resume_structure_score": structure_score
    }