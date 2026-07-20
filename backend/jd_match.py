from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Skills Database
SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "React",
    "Node.js",
    "HTML",
    "CSS",
    "SQL",
    "MongoDB",
    "AWS",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "Flask",
    "FastAPI",
    "Git",
    "GitHub",
    "Docker",
    "Kubernetes"
]


# -----------------------------
# Resume & JD Similarity
# -----------------------------
def calculate_similarity(resume_text, job_description):

    documents = [resume_text, job_description]

    tfidf = TfidfVectorizer()

    matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )

    return round(similarity[0][0] * 100, 2)


# -----------------------------
# Missing Skills
# -----------------------------
def get_missing_skills(resume_text, job_description):

    resume_skills = []

    jd_skills = []

    for skill in SKILLS:

        if skill.lower() in resume_text.lower():
            resume_skills.append(skill)

        if skill.lower() in job_description.lower():
            jd_skills.append(skill)

    missing = []

    for skill in jd_skills:

        if skill not in resume_skills:
            missing.append(skill)

    return missing