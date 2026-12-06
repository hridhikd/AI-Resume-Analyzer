
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_job_matches(resume_text):

    # Load job roles dataset
    jobs = pd.read_csv("data/job_roles.csv")

    # Prepare resume and job descriptions
    documents = [resume_text] + jobs["description"].tolist()

    # Convert text into numerical vectors
    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    # Calculate cosine similarity
    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    )[0]

    # Calculate skill coverage
    results = []

    resume_lower = resume_text.lower()

    for index, job in jobs.iterrows():

        required_skills = [
            skill.strip()
            for skill in job["skills"].split(",")
        ]

        matched_skills = [
            skill for skill in required_skills
            if skill.lower() in resume_lower
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill.lower() not in resume_lower
        ]

        if required_skills:
            coverage = (
                len(matched_skills) / len(required_skills)
            ) * 100
        else:
            coverage = 0

        similarity_score = similarity[index] * 100

        # Combined matching score
        final_score = (
            0.7 * coverage +
            0.3 * similarity_score
        )

        results.append({
            "Job Role": job["role"],
            "Match Score": round(final_score, 2),
            "Matched Skills": matched_skills,
            "Missing Skills": missing_skills
        })

    # Sort from highest to lowest score
    results = sorted(
        results,
        key=lambda x: x["Match Score"],
        reverse=True
    )

    return results
