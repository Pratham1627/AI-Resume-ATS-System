import requests


BASE_URL = "http://127.0.0.1:8000/api/v1"


def analyze_resume(
    resume_file,
    job_description: str
):
    files = {
        "resume": (
            resume_file.name,
            resume_file,
            "application/pdf"
        )
    }

    data = {
        "job_description": job_description
    }

    response = requests.post(
        f"{BASE_URL}/analyze",
        files=files,
        data=data
    )

    response.raise_for_status()

    return response.json()


def get_history():
    response = requests.get(
        f"{BASE_URL}/history"
    )

    response.raise_for_status()

    return response.json()


def delete_history(
    analysis_id: int
):
    response = requests.delete(
        f"{BASE_URL}/history/{analysis_id}"
    )

    response.raise_for_status()

    return response.json()

def delete_all_history():
    response = requests.delete(
        f"{BASE_URL}/history"
    )

    response.raise_for_status()

    return response.json()