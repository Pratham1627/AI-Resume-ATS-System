from backend.services.history_service import save_analysis

result = save_analysis(
    resume_name="test_resume.pdf",
    ats_score=85,
    missing_skills=[
        "docker",
        "aws"
    ]
)

print(result.data)