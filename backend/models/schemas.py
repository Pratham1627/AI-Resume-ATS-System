from pydantic import BaseModel
from typing import List


class AnalysisResponse(BaseModel):
    ats_score: float

    skill_match_score: float
    completeness_score: float
    length_score: float

    resume_skills: List[str]
    jd_skills: List[str]

    matched_skills: List[str]
    missing_skills: List[str]

    match_percentage: float

    suggestions: List[str]
    
    action_verb_score: int
    action_verbs: List[str]
    
    resume_structure_score: int

    found_sections: List[str]

    missing_sections: List[str]

    weak_verbs: List[str]

    weak_verb_suggestions: List[dict]

from typing import List, Optional

class HistoryResponse(BaseModel):
    id: int
    resume_name: str
    ats_score: float

    missing_skills: List[str]

    matched_skills: Optional[List[str]] = []
    match_percentage: Optional[float] = 0
    suggestions: Optional[List[str]] = []

    created_at: str