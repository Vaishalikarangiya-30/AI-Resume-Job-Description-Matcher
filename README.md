# AI-Powered Resume & Job Description Matcher

A beginner-friendly NLP project that compares a resume with a job description. It uses TF-IDF vectorization and cosine similarity to calculate text similarity, and rule-based skill extraction to show detected matching and missing skills.

## Features

- Upload a resume in PDF, DOCX, or TXT format.
- Paste a job description.
- Calculate TF-IDF cosine similarity.
- Detect skills in the resume and job description.
- Display matched skills and job-description skills not detected in the resume.
- Extract useful keywords from the job description.
- Streamlit web interface.

## Tech stack

- Python
- Streamlit
- Pandas (optional for future extension)
- scikit-learn
- TF-IDF
- Cosine similarity
- NLP text preprocessing
- PyPDF and python-docx

## Project structure

```text
AI_Resume_Job_Matcher/
├── app.py
├── matcher.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup

### 1. Create and activate a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
streamlit run app.py
```

The application will open in your browser. Upload a resume, paste a job description, and click **Analyze Match**.

## How it works

1. Text is extracted from the uploaded resume.
2. Resume and job-description text are normalized.
3. TF-IDF converts the text into numerical vectors.
4. Cosine similarity estimates how similar the two documents are.
5. A predefined skill vocabulary is used to identify skills found in each document.
6. The application displays matched skills, skills not detected in the resume, and job-description keywords.

## Important limitations

- The similarity percentage is a text-similarity measure, not a hiring probability or an objective measure of candidate quality.
- Skill extraction uses a predefined vocabulary and exact phrase matching; it may miss synonyms, abbreviations, or skills expressed differently.
- Scanned/image-only PDFs may need OCR before text can be extracted.
- The tool should support resume review, not make hiring decisions.

## Future improvements

- Add OCR for scanned resumes.
- Add semantic embeddings to understand synonyms and context.
- Allow users to add custom skills.
- Export analysis results to CSV or PDF.
- Add a section-wise resume analysis and explainable recommendations.

## Dataset

No external dataset is required. The user supplies a resume and job description at runtime. Do not upload real personal resumes to a public repository without removing personal information.

## License

For educational and portfolio use.
