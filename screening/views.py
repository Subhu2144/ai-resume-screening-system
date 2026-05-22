from django.shortcuts import render
from .models import Candidate
import pdfplumber
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


skills_list = [
    "python",
    "sql",
    "machine learning",
    "django",
    "data science",
    "tableau",
    "tensorflow",
    "numpy",
    "pandas"
]


# PDF text extract
def extract_text_from_pdf(pdf_file):
    text = ""

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text.lower()

    return text


# Skill extract
def extract_skills(text):
    found = []
    text = text.lower()

    for skill in skills_list:
        if skill in text:
            found.append(skill)

    return list(set(found))


# Experience extract
def extract_experience(text):
    exp = re.findall(r'(\d+)\s+years?', text)

    if exp:
        return exp[0] + " Years"

    return "Not Found"


# Education extract
def extract_education(text):
    education_keywords = [
        "b.tech", "m.tech", "bsc",
        "msc", "bca", "mca"
    ]

    for edu in education_keywords:
        if edu in text:
            return edu.upper()

    return "Not Found"


# Job Match (TF-IDF)
def calculate_job_match(resume_text, job_description):

    if not resume_text or not job_description:
        return 0

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    vectorizer = TfidfVectorizer(
        stop_words='english'
    )

    vectors = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    score = round(similarity * 100, 2)

    return max(score, 15)


# Upload Resume
def upload_resume(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        job_description = request.POST.get(
            'job_description'
        )

        resume = request.FILES.get('resume')

        resume_text = extract_text_from_pdf(
            resume
        )

        extracted_skills = extract_skills(
            resume_text
        )

        missing_skills = []

        for skill in skills_list:
            if skill not in extracted_skills:
                missing_skills.append(skill)

        total_skills = len(skills_list)

        score = max(
            10,
            int(
                (
                    len(extracted_skills)
                    / total_skills
                ) * 100
            )
        )

        experience = extract_experience(
            resume_text
        )

        education = extract_education(
            resume_text
        )

        job_match = calculate_job_match(
            resume_text,
            job_description
        )

        Candidate.objects.create(
            name=name,
            email=email,
            phone=phone,
            resume=resume,
            extracted_skills=", ".join(
                extracted_skills
            ),
            missing_skills=", ".join(
                missing_skills
            ),
            score=score,
            experience=experience,
            education=education,
            job_match=job_match
        )

        context = {
            "name": name,
            "email": email,
            "phone": phone,
            "skills": extracted_skills,
            "missing_skills": missing_skills,
            "score": score,
            "experience": experience,
            "education": education,
            "job_match": job_match
        }

        return render(
            request,
            "success.html",
            context
        )

    return render(
        request,
        "upload.html"
    )


# Dashboard
def dashboard(request):

    candidates = Candidate.objects.all().order_by(
        '-score',
        '-job_match'
    )

    return render(
        request,
        'dashboard.html',
        {'candidates': candidates}
    )