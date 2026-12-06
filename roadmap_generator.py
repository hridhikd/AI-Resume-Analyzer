
# Learning roadmap for different technical skills

ROADMAP = {

    "Python": [
        "Python basics and syntax",
        "Functions, loops and OOP",
        "Python mini projects"
    ],

    "SQL": [
        "SQL basics and queries",
        "Joins and subqueries",
        "Database projects"
    ],

    "Machine Learning": [
        "Introduction to Machine Learning",
        "Regression and classification",
        "Build ML projects using Scikit-learn"
    ],

    "TensorFlow": [
        "TensorFlow fundamentals",
        "Neural networks",
        "Build a deep learning project"
    ],

    "React": [
        "React fundamentals",
        "Components and hooks",
        "Build a React application"
    ],

    "Docker": [
        "Docker fundamentals",
        "Containers and images",
        "Deploy an application using Docker"
    ],

    "FastAPI": [
        "FastAPI introduction",
        "Create REST APIs",
        "Build a backend project"
    ],

    "NLP": [
        "NLP fundamentals",
        "Text preprocessing and tokenization",
        "Build a text classification project"
    ],

    "Power BI": [
        "Power BI basics",
        "Data visualization",
        "Create an interactive dashboard"
    ],

    "Git": [
        "Git fundamentals",
        "Branches and commits",
        "Upload projects to GitHub"
    ],

    "Pandas": [
        "Pandas DataFrames",
        "Data cleaning and manipulation",
        "Perform data analysis projects"
    ],

    "NumPy": [
        "NumPy arrays",
        "Array operations",
        "Numerical data analysis"
    ]
}


def generate_roadmap(missing_skills):

    roadmap = []

    for skill in missing_skills:

        topics = ROADMAP.get(
            skill,
            [
                f"Learn {skill} fundamentals",
                f"Practice {skill} with examples",
                f"Build a mini project using {skill}"
            ]
        )

        roadmap.append({
            "Skill": skill,
            "Topics": topics
        })

    return roadmap
