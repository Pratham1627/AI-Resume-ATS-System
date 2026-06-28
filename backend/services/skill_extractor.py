import re
from typing import List, Set

from backend.utils.file_utils import log_info
from backend.data.skills_database import SKILLS_DATABASE


def clean_text(text: str) -> str:
    NORMALIZATION_MAP = {
        # Node
        "node.js": "nodejs",
        "node js": "nodejs",

        # React
        "react.js": "react",
        "react js": "react",

        # Next
        "next.js": "nextjs",
        "next js": "nextjs",

        # Express
        "express.js": "express",
        "express js": "express",

        # REST
        "restful api": "rest api",
        "restful apis": "rest api",
        "rest apis": "rest api",

        # Spring
        "springboot": "spring boot",

        # ML
        "machine-learning": "machine learning",

        # AI
        "artificial intelligence": "ai",

        # NLP
        "natural language processing": "nlp",

        # GitHub
        "github.com": "github"
    }

    for old, new in NORMALIZATION_MAP.items():
        text = text.replace(old, new)

    text = re.sub(r"[^\w\s\+\#\-]", " ", text)

    return text


def extract_skills(text: str) -> List[str]:
    """
    Extract skills from resume text using regex matching.
    """
    
    text = clean_text(text)

    found_skills = set()

    for skill in SKILLS_DATABASE:

        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, text):
            found_skills.add(skill)

    skills = sorted(list(found_skills))

    log_info(
        f"Extracted {len(skills)} skills"
    )

    return skills