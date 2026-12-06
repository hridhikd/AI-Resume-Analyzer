
import re

# Technical skills dictionary
SKILLS = {

    "Programming": [
        "Python", "Java", "C", "C++", "C#",
        "JavaScript", "TypeScript", "PHP"
    ],

    "Web Development": [
        "HTML", "CSS", "React", "Angular",
        "Node.js", "Express.js", "Django",
        "Flask", "Bootstrap"
    ],

    "Database": [
        "SQL", "MySQL", "MongoDB",
        "PostgreSQL", "SQLite"
    ],

    "Data Science": [
        "Pandas", "NumPy", "Matplotlib",
        "Power BI", "Excel", "Tableau"
    ],

    "AI and Machine Learning": [
        "Machine Learning", "Deep Learning",
        "TensorFlow", "Keras", "Scikit-learn",
        "NLP", "OpenCV", "CNN"
    ],

    "Tools and Others": [
        "Git", "GitHub", "Docker",
        "AWS", "Linux", "REST API"
    ]
}


def find_skill(text, skill):

    # Match complete skill names, ignoring case
    pattern = (
        r"(?<![a-zA-Z0-9])"
        + re.escape(skill)
        + r"(?![a-zA-Z0-9])"
    )

    return re.search(pattern, text, re.IGNORECASE) is not None


def extract_skills(text):

    detected_skills = {}

    for category, skills in SKILLS.items():

        found = []

        for skill in skills:

            if find_skill(text, skill):
                found.append(skill)

        if found:
            detected_skills[category] = found

    return detected_skills
