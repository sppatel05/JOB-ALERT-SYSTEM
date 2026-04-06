from fastapi import FastAPI
from scraper import fetch_jobs
from database import jobs_collection
from fastapi import Query
from database import users_collection
from bson import ObjectId

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Job Alert System Running"}

@app.get("/fetch-jobs")
def fetch():
    return fetch_jobs()

@app.get("/jobs")
def get_jobs(location: str = None, skill: str = None):
    query = {}
    
    #Filter by locations
    if location:
        query["location"] = {"$regex": location, "$options": "i"}
        
    #Filter by skills
    if skill:
        query["tags"] = {"$regex": skill,"$options":"i"}
    
    
    jobs = list(jobs_collection.find(query, {"_id":0}))
    return {"jobs":jobs}

@app.get("/jobs/{job_id}")
def get_job(job_id: str):
    job = jobs_collection.find_one({"id": job_id},{"_id":0})
    if not job:
        return {"error": "Job not found"}
    
    return job

@app.post("/user")
def create_user(user:dict):
    users_collection.insert_one(user)
    return {"message":"User created"}

@app.get("/jobs/matched/{user_id}")
def match_jobs_user(user_id: str):
    user = users_collection.find_one({"_id": ObjectId(user_id)})
    if not user:
        return {"error": "User not found"}
    
    skills = [s.lower() for s in user.get("skills", [])]

    jobs = list(jobs_collection.find({}, {"_id": 0}))
    matched_jobs = []

    for job in jobs:
        tags = [tag.lower() for tag in job.get("tags", [])]
        score = sum(1 for skill in skills if skill in tags)
        if score > 0:
            job["match_score"] = score
            matched_jobs.append(job)

    matched_jobs.sort(key=lambda x: x["match_score"], reverse=True)

    return {"jobs": matched_jobs}

from email_utils import send_email

@app.get("/send-alert/{user_id}")
def send_alert(user_id: str):
    user = users_collection.find_one({"_id": ObjectId(user_id)})

    if not user:
        return {"error": "User not found"}

    skills = [s.lower() for s in user.get("skills", [])]
    email = user.get("email").strip()

    jobs = list(jobs_collection.find({}, {"_id": 0}))
    matched_jobs = []

    for job in jobs:
        tags = [tag.lower() for tag in job.get("tags", [])]

        score = sum(1 for skill in skills if skill in tags)

        if score > 0:
            matched_jobs.append(job)

    content = "Top Job Matches:\n\n"
    for job in matched_jobs[:5]:
        content = "TEST EMAIL WORKING "

    send_email(email, "Your Job Matches ", content)

    return {"message": "Email sent"}
    print(" send_alert called")
    print("Email:", email)