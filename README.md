# AI Resume Analyzer and Job Recommendation System

## 1. Project Overview

The AI Resume Analyzer and Job Recommendation System is a Python-based application that analyzes resumes and identifies technical skills. It compares the extracted skills with different job roles and recommends suitable career opportunities.

The application also identifies missing skills and generates a personalized learning roadmap to help users improve their technical knowledge.

## 2. Objectives

- Extract text from PDF and DOCX resumes.
- Identify technical skills from resumes.
- Compare resume content with different job roles.
- Calculate job matching scores.
- Recommend suitable career roles.
- Identify missing skills.
- Generate personalized learning roadmaps.
- Provide downloadable PDF analysis reports.

## 3. Key Features

1. Resume Upload – Supports PDF and DOCX formats.
2. Text Extraction – Extracts resume content automatically.
3. Skill Extraction – Identifies technical skills and categorizes them.
4. Job Matching – Compares resumes against six job roles.
5. Match Score – Calculates an estimated job matching percentage.
6. Skill Gap Analysis – Displays matched and missing skills.
7. Learning Roadmap – Suggests learning topics for missing skills.
8. Interactive Dashboard – Displays job matching scores using charts.
9. PDF Report – Allows users to download their analysis results.

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- TF-IDF and Cosine Similarity
- PyPDF
- python-docx
- Plotly
- ReportLab

## 5. Job Roles Supported

- Python Developer
- Data Analyst
- Machine Learning Engineer
- AI Engineer
- Web Developer
- NLP Engineer

## 6. Matching Methodology

The system uses two factors to calculate an estimated job matching score:

- Skill Coverage: 70%
- TF-IDF Cosine Similarity: 30%

Final Match Score = (0.7 × Skill Coverage) + (0.3 × Similarity Score)

The score is an educational estimate and should not be treated as a validated recruitment assessment.

## 7. Project Structure

```text
ai_resume_analyzer/
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── job_roles.csv
│   └── skill_dictionary.csv
│
├── sample_resumes/
├── reports/
└── tests/
```

## 8. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd ai_resume_analyzer
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
streamlit run app.py
```

## 9. Responsible AI and Privacy

The application focuses on job-related technical skills and resume content.

It is designed not to use gender, age, religion, nationality, marital status, disability, or photographs for job matching.

The matching score is only a recommendation and should not be used as the sole basis for recruitment decisions.

Users should avoid uploading sensitive personal information unnecessarily. Resumes should not be committed to a public GitHub repository.

## 10. Future Enhancements

- Improve skill extraction using NLP.
- Add more job roles and skill categories.
- Improve resume analysis accuracy.
- Add advanced resume feedback.
- Deploy the application online.

## 11. Conclusion

The AI Resume Analyzer and Job Recommendation System helps users understand their technical skills, explore suitable job opportunities, identify skill gaps, and plan their learning journey.
