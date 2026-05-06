import streamlit as st
from preprocessing import preprocess_text
from scorer import rank_resumes
from file_reader import read_file
import tempfile

st.title("📄 AI Resume Screening System")

# Upload job description
jd_file = st.file_uploader("Upload Job Description (TXT)", type=["txt"])

# Upload resumes
resume_files = st.file_uploader(
    "Upload Resumes (PDF/DOCX/TXT)",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if jd_file and resume_files:
    # Save job description temporarily
    with tempfile.NamedTemporaryFile(delete=False) as tmp_jd:
        tmp_jd.write(jd_file.read())
        jd_path = tmp_jd.name

    job_desc = preprocess_text(read_file(jd_path))

    resume_texts = []
    file_names = []

    for uploaded_file in resume_files:
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(uploaded_file.read())
            file_path = tmp.name

        text = preprocess_text(read_file(file_path))
        resume_texts.append(text)
        file_names.append(uploaded_file.name)

    scores = rank_resumes(resume_texts, job_desc)

    results = list(zip(file_names, scores))
    results.sort(key=lambda x: x[1], reverse=True)

    st.subheader("📊 Ranking Results")

    for i, (file, score) in enumerate(results, start=1):
        st.write(f"{i}. {file} → {score*100:.2f}%")