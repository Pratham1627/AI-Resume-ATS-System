from backend.services.resume_quality_analyzer import (
    analyze_action_verbs
)

from backend.services.resume_structure_analyzer import (
    analyze_resume_structure
)

from backend.services.weak_verb_analyzer import (
    analyze_weak_verbs
)


def analyze_resume_quality(resume_text: str) -> dict:
    """
    Run all NLP analyzers and combine their results.
    """

    action_result = analyze_action_verbs(
        resume_text
    )

    structure_result = analyze_resume_structure(
        resume_text
    )

    weak_result = analyze_weak_verbs(
        resume_text
    )

    return {

        "action_verbs": action_result,

        "structure": structure_result,

        "weak_verbs": weak_result

    }