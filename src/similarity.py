from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(job_desc, resume_text):
    tfidf = TfidfVectorizer()

    vectors = tfidf.fit_transform([job_desc, resume_text])

    score = cosine_similarity(vectors[0:1], vectors[1:2])

    return round(score[0][0] * 100, 2)