import spacy

nlp = spacy.load("en_core_web_sm")

ACTION_VERBS = {
    "develop",
    "design",
    "implement",
    "optimize",
    "build",
    "create",
    "lead",
    "manage",
    "analyze",
    "deploy",
    "improve",
    "integrate",
    "test",
    "automate",
    "architect",
}


def analyze_action_verbs(text: str) -> dict:
    """
    Analyze action verbs present in a resume.
    """

    doc = nlp(text)

    found = set()

    for token in doc:

        if (
            token.pos_ == "VERB"
            and token.lemma_.lower() in ACTION_VERBS
        ):
            found.add(token.lemma_.lower())

    count = len(found)

    if count >= 10:
        score = 100
    elif count >= 8:
        score = 90
    elif count >= 6:
        score = 80
    elif count >= 4:
        score = 70
    elif count >= 2:
        score = 60
    else:
        score = 40

    return {
        "count": count,
        "score": score,
        "verbs": sorted(found)
    }