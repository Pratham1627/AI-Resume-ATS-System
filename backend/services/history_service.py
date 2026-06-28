from backend.core.database import supabase


def save_analysis(
    resume_name: str,
    ats_score: float,
    missing_skills: list,
    matched_skills: list,
    match_percentage: float,
    suggestions: list
):
    """
    Save ATS analysis to Supabase.
    """

    data = {
        "resume_name": resume_name,
        "ats_score": ats_score,
        "missing_skills": missing_skills,
        "matched_skills": matched_skills,
        "match_percentage": match_percentage,
        "suggestions": suggestions
    }
    print("Saving Analysis:")
    print(data)

    return (
        supabase
        .table("resume_history")
        .insert(data)
        .execute()
    )
    
def get_analysis_history():
    """
    Get all ATS analyses from Supabase.
    """

    result = (
        supabase
        .table("resume_history")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )
    
    return result.data
    
    
def delete_analysis(
    analysis_id: int
):
    """
    Delete an ATS analysis by ID.
    """

    result = (
        supabase
        .table("resume_history")
        .delete()
        .eq("id", analysis_id)
        .execute()
    )
    return len(result.data) > 0

def delete_all_analysis():
    """
    Delete all ATS analyses from Supabase.
    """

    result = (
        supabase
        .table("resume_history")
        .delete()
        .neq("id", 0)
        .execute()
    )

    return result.data