from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException
)

from backend.utils.file_utils import (
    validate_file_extension,
    validate_file_size
)

from backend.services.history_service import (
    save_analysis,
    get_analysis_history,
    delete_analysis,
    delete_all_analysis
)

from backend.models.schemas import (
    AnalysisResponse,
    HistoryResponse
)

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException,
    Path
)

from typing import List

from backend.services.resume_parser import parse_resume
from backend.services.jd_matcher import compare_resume_to_jd
from backend.services.ats_scorer import calculate_ats_score
from backend.services.suggester import generate_suggestions

from backend.services.nlp_resume_analyzer import (
    analyze_resume_quality
)

router = APIRouter(
    prefix="/api/v1",
    tags=["ATS Resume Analyzer"]
)


@router.get("/health")
def health_check():
    """
    Health check endpoint.
    """

    return {
        "status": "ok",
        "message": "ATS Resume Analyzer API is running"
    }

@router.get(
    "/history",
    response_model=List[HistoryResponse]
)
def get_history():
    """
    Get all previous ATS analyses.
    """

    return get_analysis_history() 

@router.delete("/history/{analysis_id}")
def delete_history(
    analysis_id: int = Path(...)
):
    """
    Delete a stored ATS analysis.
    """

    result = delete_analysis(
        analysis_id
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found."
        )

    return {
        "message": "Analysis deleted successfully."
    }   


@router.delete("/history")
def delete_all_history():
    """
    Delete all stored ATS analyses.
    """

    delete_all_analysis()

    return {
        "message": "All history deleted successfully."
    }

@router.post(
    "/analyze",
    response_model=AnalysisResponse
)
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form("")
):
    """
    Analyze resume against a job description.
    """

    try:
        # Read uploaded file
        file_data = await resume.read()

        validate_file_size(len(file_data))

        filename = resume.filename

        if not filename:
            raise HTTPException(
                status_code=400,
                detail="Invalid filename."
            )
        
        validate_file_extension(filename)    

        filename = filename.lower()

        # Determine file type
        if filename.endswith(".pdf"):
            file_type = "pdf"

        elif filename.endswith(".docx"):
            file_type = "docx"

        else:
            raise HTTPException(
                status_code=400,
                detail="Only PDF and DOCX files are supported."
            )

        # Extract text from resume
        resume_text = parse_resume(
            file_data=file_data,
            file_type=file_type
        )

        # Compare resume with JD
        jd_result = compare_resume_to_jd(
            resume_text=resume_text,
            jd_text=job_description
        )
        
        quality_result = analyze_resume_quality(
            resume_text
        )

        # Calculate ATS score
        score_result = calculate_ats_score(
            resume_text=resume_text,
            match_percentage=jd_result["match_percentage"],
            action_verb_score=quality_result["action_verbs"]["score"],
            structure_score=quality_result["structure"]["score"],
            has_job_description=bool(job_description.strip())
        )
        
        print("=" * 80)
        print("QUALITY RESULT")
        print(quality_result)
        print("=" * 80)

        # Generate suggestions
        suggestions = generate_suggestions(
            ats_score=score_result["ats_score"],
            missing_skills=jd_result["missing_skills"]
        )
        
        save_analysis(
            resume_name=resume.filename,
            ats_score=score_result["ats_score"],
            missing_skills=jd_result["missing_skills"],
            matched_skills=jd_result["matched_skills"],
            match_percentage=jd_result["match_percentage"],
            suggestions=suggestions
        )

        return {
            "ats_score": score_result["ats_score"],

            "skill_match_score":
                score_result["skill_match_score"],

            "completeness_score":
                score_result["completeness_score"],

            "length_score":
                score_result["length_score"],

            "resume_skills":
                jd_result["resume_skills"],

            "jd_skills":
                jd_result["jd_skills"],

            "matched_skills":
                jd_result["matched_skills"],

            "missing_skills":
                jd_result["missing_skills"],

            "match_percentage":
                jd_result["match_percentage"],

            "suggestions":
                suggestions,
            
            "action_verb_score":
                quality_result["action_verbs"]["score"],

            "action_verbs":
                quality_result["action_verbs"]["verbs"],

            "resume_structure_score":
                quality_result["structure"]["score"],

            "found_sections":
                quality_result["structure"]["found_sections"],

            "missing_sections":
                quality_result["structure"]["missing_sections"],

            "weak_verbs":
                quality_result["weak_verbs"]["weak_verbs"],

            "weak_verb_suggestions":
                quality_result["weak_verbs"]["suggestions"],    
        }

    except HTTPException:
        raise

    except Exception as e:
        print("ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
    )