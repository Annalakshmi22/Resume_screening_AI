import re

SKILLS_DB = [
    "python", "java", "c++", "sql", "mysql", "pandas", "numpy",
    "machine learning", "deep learning", "nlp", "data analysis",
    "excel", "power bi", "tableau", "tensorflow", "keras",
    "communication", "teamwork", "leadership"
]

# ---------- CLEAN TEXT ----------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    return text


# ---------- EXTRACT SKILLS ----------
def extract_skills(text):
    text = clean_text(text)
    found_skills = []

    for skill in SKILLS_DB:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text):
            found_skills.append(skill)

    return list(set(found_skills))


# ---------- SMART MATCH ----------
def match_skills(job_desc, resume_skills):
    job_desc = clean_text(job_desc)

    matched = []

    for skill in resume_skills:
        skill_clean = skill.lower()

        # remove spaces for flexible matching
        skill_nospace = skill_clean.replace(" ", "")

        job_nospace = job_desc.replace(" ", "")

        # condition 1: exact match
        if skill_clean in job_desc:
            matched.append(skill)

        # condition 2: flexible match (powerbi vs power bi)
        elif skill_nospace in job_nospace:
            matched.append(skill)

    return list(set(matched))