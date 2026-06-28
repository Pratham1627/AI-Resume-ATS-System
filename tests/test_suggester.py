from backend.services.suggester import (
    generate_suggestions
)

result = generate_suggestions(
    ats_score=78,
    missing_skills=[
        "docker",
        "aws"
    ]
)

for suggestion in result:
    print(suggestion)