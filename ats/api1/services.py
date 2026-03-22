# This is FAKE ATS (for now)

def fetch_jobs():
    return [
        {
            "id": "1",
            "title": "Backend Developer",
            "location": "Remote",
            "status": "OPEN",
            "url": "https://ats.com/job/1"
        }
    ]


def create_candidate(data):
    return {
        "message": "Candidate created in ATS",
        "candidate": data
    }


def fetch_applications(job_id):
    return [
        {
            "id": "101",
            "name": "Karishma",
            "email": "test@gmail.com",
            "status": "APPLIED"
        }
    ]