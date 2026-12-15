import streamlit as st
from matcher import extract_text_from_file, analyze_match

st.set_page_config(page_title="AI Resume & Job Matcher", page_icon="🤖", layout="wide")
st.title("🤖 AI-Powered Resume & Job Description Matcher")
st.caption("Compare a resume with a job description using TF-IDF similarity and skill extraction.")

with st.sidebar:
    st.header("About this project")
    st.write("This project uses scikit-learn TF-IDF and cosine similarity to estimate text similarity and identify matching skills.")
    st.info("This is a learning/demo tool. Its score is not a hiring decision or a guarantee of job suitability.")

left, right = st.columns(2)
with left:
    st.subheader("1. Upload resume")
    resume_file = st.file_uploader("Upload PDF, DOCX or TXT", type=["pdf", "docx", "txt"])
with right:
    st.subheader("2. Job description")
    job_text = st.text_area("Paste the job description here", height=240, placeholder="Paste the complete job description...")

if st.button("Analyze Match", type="primary", use_container_width=True):
    if not resume_file:
        st.error("Please upload a resume.")
    elif not job_text.strip():
        st.error("Please paste a job description.")
    else:
        try:
            resume_text = extract_text_from_file(resume_file)
            if not resume_text.strip():
                st.error("No readable text was found in the uploaded file.")
            else:
                result = analyze_match(resume_text, job_text)
                st.divider()
                st.subheader("3. Match results")
                c1, c2, c3 = st.columns(3)
                c1.metric("Text similarity", f"{result['similarity']:.1f}%")
                c2.metric("Matched skills", str(len(result["matched_skills"])))
                c3.metric("Skills to review", str(len(result["missing_skills"])))

                st.progress(min(result["similarity"] / 100, 1.0))
                st.caption("Similarity is calculated using TF-IDF vectors and cosine similarity. It is not a probability of getting hired.")

                a, b = st.columns(2)
                with a:
                    st.markdown("**Matched skills**")
                    if result["matched_skills"]:
                        st.success(", ".join(result["matched_skills"]))
                    else:
                        st.write("No skills from the built-in list were detected in both texts.")
                with b:
                    st.markdown("**Skills mentioned in the job description but not detected in the resume**")
                    if result["missing_skills"]:
                        st.warning(", ".join(result["missing_skills"]))
                    else:
                        st.success("All detected job-description skills also appear in the resume.")

                st.markdown("**Suggested resume keywords**")
                st.write(", ".join(result["job_keywords"]) if result["job_keywords"] else "No keywords extracted.")

                with st.expander("View extracted resume text"):
                    st.text(resume_text[:12000])
        except Exception as exc:
            st.error(f"Could not analyze the files: {exc}")
