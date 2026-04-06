import requests
from database import jobs_collection

def fetch_jobs():
    url = "https://remoteok.com/api"
    
    response = requests.get(url)
    data = response.json()

    # First item is metadata → skip
    jobs = data[1:]

    for job in jobs:
        job_data = {
            "id": job.get("id"),
            "title": job.get("position"),
            "company": job.get("company"),
            "location": job.get("location"),
            "tags": job.get("tags"),
            "url": job.get("url")
        }
        # Avoid duplicates
        if not jobs_collection.find_one({"id": job_data["id"]}):
            jobs_collection.insert_one(job_data)

    return {"message": f"{len(jobs)} jobs processed"}