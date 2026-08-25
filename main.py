from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
import io

# Create FastAPI application
app = FastAPI()

# Allow frontend to connect with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# List of skills
SKILLS = [
    "python",
    "java",
    "javascript",
    "html",
    "css",
    "react",
    "node.js",
    "express",
    "fastapi",
    "django",
    "flask",
    "sql",
    "mysql",
    "mongodb",
    "postgresql",
    "git",
    "github",
    "machine learning",
    "data structures",
    "aws",
    "excel",
    "power bi"
]


# Function to find skills
def extract_skills(text):

    # Convert text to lowercase
    text = text.lower()

    # Empty list to store found skills
    found_skills = []

    # Check every skill
    for skill in SKILLS:

        if skill in text:
            found_skills.append(skill)

    return found_skills


# Resume Analyzer API
@app.post("/analyze")
async def analyze_resume(

    resume: UploadFile = File(...),
    job_description: str = Form(...)

):

    # Check whether the uploaded file is PDF
    if not resume.filename.endswith(".pdf"):

        return {
            "error": "Please upload a PDF file."
        }


    # Read uploaded resume
    file_content = await resume.read()

    # Convert file into readable format
    pdf_file = io.BytesIO(file_content)

    # Read PDF
    reader = PdfReader(pdf_file)


    # Store resume text
    resume_text = ""


    # Read every page in the resume
    for page in reader.pages:

        text = page.extract_text()

        if text:
            resume_text += text


    # Extract skills from resume
    resume_skills = extract_skills(resume_text)


    # Extract skills from job description
    job_skills = extract_skills(job_description)


    # Store matched skills
    matched_skills = []


    # Check matching skills
    for skill in job_skills:

        if skill in resume_skills:
            matched_skills.append(skill)


    # Store missing skills
    missing_skills = []


    # Find missing skills
    for skill in job_skills:

        if skill not in resume_skills:
            missing_skills.append(skill)


    # Calculate match score
    if len(job_skills) > 0:

        score = (
            len(matched_skills)
            /
            len(job_skills)
        ) * 100

    else:

        score = 0


    # Round score
    score = round(score)


    # Store suggestions
    suggestions = []


    # Generate suggestions based on score
    if score < 50:

        suggestions.append(
            "Your resume has a low match. Add relevant skills and projects."
        )

    elif score < 80:

        suggestions.append(
            "Your resume has a moderate match. Consider learning the missing skills."
        )

    else:

        suggestions.append(
            "Your resume has a strong match with this job description."
        )


    # Add missing skills suggestion
    if missing_skills:

        suggestions.append(
            "Missing skills: " +
            ", ".join(missing_skills)
        )


    # Return result
    return {

        "resume_skills": resume_skills,

        "job_skills": job_skills,

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "match_score": score,

        "suggestions": suggestions

    }


# Home API
@app.get("/")
def home():

    return {

        "message": "AI-Powered Resume Analyzer API is running!"

    }