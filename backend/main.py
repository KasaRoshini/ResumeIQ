from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from jd_match import calculate_similarity, get_missing_skills
from interview import generate_questions
import shutil
import os
import fitz
import re

app = FastAPI(
    title="ResumeIQ API",
    description="AI Resume Analyzer & Mock Interview Platform",
    version="1.0.0"
)

# -------------------------------
# Enable CORS
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Create uploads folder
# -------------------------------
os.makedirs("uploads", exist_ok=True)

# -------------------------------
# Skills Database
# -------------------------------
SKILLS = [
    "Python", "Java", "C", "C++", "JavaScript", "React",
    "Node.js", "HTML", "CSS", "SQL", "MongoDB", "AWS",
    "Machine Learning", "Deep Learning", "TensorFlow",
    "Flask", "FastAPI", "Git", "GitHub", "Docker", "Kubernetes"
]


@app.get("/")
def home():
    return {
        "message": "Welcome to ResumeIQ",
        "status": "Running Successfully"
    }


# -------------------------------
# Upload Resume
# -------------------------------
@app.post("/upload")
def upload_resume(file: UploadFile = File(...)):

    file_path = os.path.join("uploads", file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    doc = fitz.open(file_path)

    text = ""
    for page in doc:
        text += page.get_text()

    doc.close()

    # -------------------------------
    # Name
    # -------------------------------
    lines = text.split("\n")
    name = "Not Found"

    for line in lines:
        line = line.strip()

        if len(line) > 3 and len(line.split()) <= 4:
            name = line
            break

    # -------------------------------
    # Email
    # -------------------------------
    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    # -------------------------------
    # Phone
    # -------------------------------
    phone = re.findall(
        r"\b\d{10}\b",
        text
    )

    # -------------------------------
    # Skills
    # -------------------------------
    found_skills = []

    for skill in SKILLS:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    # -------------------------------
    # ATS Score (Improved)
    # -------------------------------
    score = 0

    # Contact Details (15 Marks)
    if name != "Not Found":
        score += 5

    if email:
        score += 5

    if phone:
        score += 5

    # Skills (Maximum 40 Marks)
    score += min(len(found_skills) * 4, 40)

    # Education (10 Marks)
    education_keywords = [
        "b.tech",
        "btech",
        "bachelor",
        "engineering",
        "computer science"
    ]

    if any(word in text.lower() for word in education_keywords):
        score += 10

    # Projects (10 Marks)
    project_count = text.lower().count("project")
    score += min(project_count * 5, 10)

    # Experience (10 Marks)
    if "experience" in text.lower():
        score += 10

    # Internship (10 Marks)
    if "intern" in text.lower():
        score += 10

    # Certifications (15 Marks)
    if "certificate" in text.lower() or "certification" in text.lower():
        score += 15

    score = min(score, 100)

    return {
        "name": name,
        "email": email[0] if email else "Not Found",
        "phone": phone[0] if phone else "Not Found",
        "skills": found_skills,
        "ats_score": score,
        "resume_text": text
    }


# -------------------------------
# Request Model
# -------------------------------
class JDRequest(BaseModel):
    resume_text: str
    job_description: str


# -------------------------------
# Match Resume
# -------------------------------
@app.post("/match")
def match_resume(data: JDRequest):

    match_score = calculate_similarity(
        data.resume_text,
        data.job_description
    )

    missing = get_missing_skills(
        data.resume_text,
        data.job_description
    )

    suggestions = []

    if len(missing) == 0:
        suggestions.append(
            "Excellent! Your resume matches the Job Description."
        )
    else:
        for skill in missing:
            suggestions.append(
                f"Consider learning or adding {skill} to your resume."
            )

    return {
        "match_score": f"{match_score}%",
        "missing_skills": missing,
        "suggestions": suggestions
    }


# -------------------------------
# AI Mock Interview
# -------------------------------
@app.post("/interview")
def interview(data: JDRequest):

    skills = []

    for skill in SKILLS:
        if skill.lower() in data.resume_text.lower():
            skills.append(skill)

    questions = generate_questions(skills)

    return {
        "questions": questions
    }