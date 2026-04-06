# 🚀 Smart Job Alert System

## 📌 Overview
A backend-driven job alert system built using FastAPI and MongoDB that fetches real-time job listings, stores them in a database, and provides personalized job recommendations with automated email notifications.

---

## 🔥 Features
- Fetch real-time job listings from external API (RemoteOK)
- Store and manage jobs in MongoDB
- Filter jobs based on skills and preferences
- Personalized job matching using scoring algorithm
- Automated email alerts for top job matches

---

## 🛠 Tech Stack
- FastAPI (Backend Framework)
- MongoDB (Database)
- Python
- SMTP (Email Integration)

---

## 📦 API Endpoints

### Jobs
- `GET /jobs` → Get all jobs
- `GET /jobs/{job_id}` → Get job by ID

### Matching
- `GET /jobs/matched/{user_id}` → Get matched jobs for user

### Alerts
- `GET /send-alert/{user_id}` → Send job alerts via email

---

## 🧠 How it works
1. Jobs are fetched from RemoteOK API
2. Stored in MongoDB
3. Users are created with skills
4. Matching algorithm scores jobs based on skills
5. Top matches are sent via email

---

## ⚙️ Setup Instructions

```bash
# Clone repo
git clone https://github.com/your-username/job-alert-system.git

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
