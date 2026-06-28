# tests/test_skill_extractor.py

from backend.services.skill_extractor import extract_skills

text = """
Python
Node.js
React.js
Express.js
MongoDB
Docker
AWS
"""

print(extract_skills(text))