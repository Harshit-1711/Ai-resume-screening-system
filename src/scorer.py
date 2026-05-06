from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(resumes, job_desc):
    documents = [job_desc] + resumes

    tfidf = TfidfVectorizer()
    tfidf_matrix = tfidf.fit_transform(documents)

    scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    return scores