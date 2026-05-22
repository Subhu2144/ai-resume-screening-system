# AI Resume Screening System

A Django + Machine Learning based ATS-style Resume Screening System.

## Features
- Resume Upload (PDF)
- PDF Parsing
- Skill Extraction
- Resume Score
- Job Match (TF-IDF)
- Experience Detection
- Education Detection
- Missing Skills
- Candidate Ranking Dashboard
- ATS-style UI

## Tech Stack
- Python
- Django
- Scikit-learn
- PDFPlumber
- SQLite
- HTML/CSS

## Run Locally
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
