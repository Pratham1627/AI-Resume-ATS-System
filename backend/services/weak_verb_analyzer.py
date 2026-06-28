import spacy

nlp = spacy.load("en_core_web_sm")

WEAK_VERBS = {
    "work": "develop",
    "help": "implement",
    "assist": "develop",
    "support": "build",
    "participate": "lead",
    "responsible": "managed",
    "involve": "develop",
}


def analyze_weak_verbs(text: str) -> dict:
    """
    Detect weak action verbs and suggest stronger alternatives.
    """

    doc = nlp(text)

    detected = []

    suggestions = []

    for token in doc:

        lemma = token.lemma_.lower()

        if lemma in WEAK_VERBS:

            detected.append(token.text)

            suggestions.append(
                {
                    "replace": token.text,
                    "with": WEAK_VERBS[lemma]
                }
            )

    return {
        "count": len(detected),
        "weak_verbs": detected,
        "suggestions": suggestions
    }