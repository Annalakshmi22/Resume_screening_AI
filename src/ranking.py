def rank_candidates(resume_names, scores):
    ranked = sorted(zip(resume_names, scores), key=lambda x: x[1], reverse=True)
    return ranked