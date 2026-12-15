import io
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "sql", "excel", "power bi", "tableau", "pandas", "numpy",
    "matplotlib", "seaborn", "scikit-learn", "machine learning",
    "deep learning", "artificial intelligence", "generative ai", "llm",
    "large language models", "prompt engineering", "langchain", "llamaindex",
    "nlp", "natural language processing", "tensorflow", "pytorch",
    "streamlit", "flask", "fastapi", "rest api", "api integration",
    "data cleaning", "data preprocessing", "exploratory data analysis",
    "eda", "data visualization", "statistics", "regression", "classification",
    "communication", "problem solving", "git", "github", "mongodb", "mysql"
]

def extract_text_from_file(uploaded_file):
    name = uploaded_file.name.lower()
    raw = uploaded_file.getvalue()

    if name.endswith(".txt"):
        return raw.decode("utf-8", errors="ignore")

    if name.endswith(".pdf"):
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(raw))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    if name.endswith(".docx"):
        from docx import Document
        document = Document(io.BytesIO(raw))
        return "\n".join(p.text for p in document.paragraphs)

    raise ValueError("Unsupported file format. Please upload PDF, DOCX or TXT.")

def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()

def find_skills(text):
    normalized = normalize(text)
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(found)

def extract_keywords(job_text, limit=15):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=limit)
    matrix = vectorizer.fit_transform([job_text])
    terms = vectorizer.get_feature_names_out()
    scores = matrix.toarray()[0]
    ranked = sorted(zip(terms, scores), key=lambda item: item[1], reverse=True)
    return [term for term, score in ranked if score > 0]

def analyze_match(resume_text, job_text):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    vectors = vectorizer.fit_transform([resume_text, job_text])
    similarity = float(cosine_similarity(vectors[0:1], vectors[1:2])[0][0] * 100)

    resume_skills = set(find_skills(resume_text))
    job_skills = set(find_skills(job_text))
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)

    return {
        "similarity": similarity,
        "matched_skills": matched,
        "missing_skills": missing,
        "job_keywords": extract_keywords(job_text),
    }
