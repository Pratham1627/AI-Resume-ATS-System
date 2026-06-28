from backend.models.schemas import (
    ATSResponse,
    JDComparison
)

response = ATSResponse(
    resume_name="Pratham_Resume.pdf",
    ats_score=84,

    matched_skills=["Python", "FastAPI"],
    missing_skills=["Docker", "AWS"],

    suggestions=[
        "Add Docker projects",
        "Mention AWS experience"
    ],

    strengths=[
        "Strong backend skills"
    ],

    warnings=[
        "Missing cloud technologies"
    ],

    jd_comparison=JDComparison(
        match_percentage=84,
        semantic_similarity=0.82,

        matched_keywords=[
            "Python",
            "FastAPI"
        ],

        missing_keywords=[
            "Docker",
            "AWS"
        ],

        skills_gap=[
            "Docker",
            "AWS"
        ]
    )
)

print(response)