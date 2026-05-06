from file_reader import read_file
import os
from preprocessing import preprocess_text 
from scorer import rank_resumes

# Load job description
with open("../data/job_description.txt", "r") as f:
    job_desc = preprocess_text(f.read())

# Load resumes
resume_texts = []
resume_files = os.listdir("../data/resumes")

resume_folder = "../data/resumes"
resume_files = os.listdir(resume_folder)

for file in resume_files:
    file_path = os.path.join(resume_folder, file)
    
    raw_text = read_file(file_path)   # 👈 NEW LINE
    text = preprocess_text(raw_text)
    
    resume_texts.append(text)
# Rank resumes
scores = rank_resumes(resume_texts, job_desc)

# Display results
results = list(zip(resume_files, scores))
results.sort(key=lambda x: x[1], reverse=True)

print("\n📊 Resume Ranking:\n")
for file, score in results:
    print(f"{file} → Score: {score * 100:.2f}%")