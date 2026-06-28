import re

SECTION_KEYWORDS = {
    "summary": [
        "summary",
        "profile",
        "objective",
        "about me",
    ],

    "education": [
        "education",
        "academic",
        "qualification",
    ],

    "experience": [
        "experience",
        "work experience",
        "employment",
        "professional experience",
    ],

    "projects": [
        "projects",
        "project",
    ],

    "skills": [
        "skills",
        "technical skills",
        "technologies",
    ],

    "certifications": [
        "certifications",
        "certificates",
        "licenses",
    ],

    "achievements": [
        "achievements",
        "awards",
        "accomplishments",
    ],
}


def analyze_resume_structure(text: str) -> dict:
    """
    Detect resume sections by analyzing headings.
    """

    lines = [
        line.strip().lower()
        for line in text.splitlines()
        if line.strip()
    ]

    found_sections = []
    missing_sections = []

    for section, keywords in SECTION_KEYWORDS.items():

        found = False

        for line in lines:

            for keyword in keywords:

                if (
                    line == keyword
                    or line.startswith(keyword + " ")
                    or line.endswith(" " + keyword)
                ):
                    found = True
                    break

            if found:
                break

        if found:
            found_sections.append(section.title())
        else:
            missing_sections.append(section.title())

    total = len(SECTION_KEYWORDS)

    score = round(
        len(found_sections) / total * 100
    )

    return {
        "score": score,
        "found_sections": found_sections,
        "missing_sections": missing_sections,
    }