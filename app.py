
import streamlit as st
import pandas as pd
import io

import plotly.express as px

from resume_parser import extract_text
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import calculate_job_matches
from roadmap_generator import generate_roadmap

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


# ---------------------------------
# PDF REPORT GENERATOR
# ---------------------------------

def create_pdf_report(selected_job, detected_skills, roadmap):

    buffer = io.BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4
    y = height - 50

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "AI Resume Analysis Report")

    y -= 40

    pdf.setFont("Helvetica", 12)

    pdf.drawString(
        50, y,
        "Job Role: " + selected_job["Job Role"]
    )

    y -= 25

    pdf.drawString(
        50, y,
        "Match Score: " + str(selected_job["Match Score"]) + "%"
    )

    y -= 40

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Detected Technical Skills")

    y -= 25

    pdf.setFont("Helvetica", 10)

    for category, skills in detected_skills.items():

        if y < 60:
            pdf.showPage()
            y = height - 50
            pdf.setFont("Helvetica", 10)

        line = category + ": " + ", ".join(skills)

        pdf.drawString(50, y, line[:100])
        y -= 20

    y -= 15

    sections = [
        ("Matched Skills", selected_job["Matched Skills"]),
        ("Missing Skills", selected_job["Missing Skills"])
    ]

    for heading, skills in sections:

        if y < 80:
            pdf.showPage()
            y = height - 50

        pdf.setFont("Helvetica-Bold", 14)
        pdf.drawString(50, y, heading)

        y -= 25

        pdf.setFont("Helvetica", 10)

        content = ", ".join(skills) if skills else "None"

        pdf.drawString(50, y, content[:100])

        y -= 35

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Personalized Learning Roadmap")

    y -= 30

    pdf.setFont("Helvetica", 10)

    for item in roadmap:

        if y < 80:
            pdf.showPage()
            y = height - 50
            pdf.setFont("Helvetica", 10)

        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(50, y, item["Skill"])

        y -= 20

        pdf.setFont("Helvetica", 10)

        for topic in item["Topics"]:

            if y < 60:
                pdf.showPage()
                y = height - 50
                pdf.setFont("Helvetica", 10)

            pdf.drawString(65, y, "- " + topic[:90])

            y -= 18

    pdf.save()

    buffer.seek(0)

    return buffer


# ---------------------------------
# STREAMLIT PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume to discover your "
    "technical skills and suitable job roles."
)

st.divider()


# ---------------------------------
# RESUME UPLOAD
# ---------------------------------

uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf", "docx"]
)


if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    # ---------------------------------
    # RESUME TEXT EXTRACTION
    # ---------------------------------

    resume_text = extract_text(uploaded_file)

    cleaned_text = clean_text(resume_text)

    st.subheader("Extracted Resume Text")

    st.text_area(
        "Resume Content",
        resume_text,
        height=200
    )

    st.divider()

    # ---------------------------------
    # SKILL EXTRACTION
    # ---------------------------------

    st.subheader("Your Technical Skills")

    detected_skills = extract_skills(cleaned_text)

    total_skills = sum(
        len(skills)
        for skills in detected_skills.values()
    )

    st.metric("Total Skills Found", total_skills)

    if detected_skills:

        for category, skills in detected_skills.items():

            st.write(f"### {category}")

            st.write(", ".join(skills))

    else:

        st.warning("No technical skills detected.")

    st.divider()

    # ---------------------------------
    # JOB ROLE MATCHING
    # ---------------------------------

    job_results = calculate_job_matches(cleaned_text)

    st.subheader("📊 Job Role Match Dashboard")

    st.write("### Match Scores for All Job Roles")

    chart_data = pd.DataFrame(job_results)

    fig = px.bar(
        chart_data,
        x="Job Role",
        y="Match Score",
        title="Resume Match Score by Job Role",
        color="Match Score",
        range_y=[0, 100]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ---------------------------------
    # JOB ROLE SELECTION
    # ---------------------------------

    st.write("### 🎯 Explore a Job Role")

    role_names = [
        job["Job Role"]
        for job in job_results[:3]
    ]

    selected_role = st.selectbox(
        "Select your target job role:",
        role_names
    )

    selected_job = next(
        job for job in job_results
        if job["Job Role"] == selected_role
    )

    st.metric(
        "Your Match Score",
        f"{selected_job['Match Score']}%"
    )

    # ---------------------------------
    # MATCHED SKILLS
    # ---------------------------------

    st.write("### ✅ Matched Skills")

    st.write(
        ", ".join(selected_job["Matched Skills"]) or "None"
    )

    # ---------------------------------
    # MISSING SKILLS
    # ---------------------------------

    st.write("### 📌 Skills to Improve")

    st.write(
        ", ".join(selected_job["Missing Skills"]) or "None"
    )

    # ---------------------------------
    # LEARNING ROADMAP
    # ---------------------------------

    st.write("### 📚 Personalized Learning Roadmap")

    roadmap = generate_roadmap(
        selected_job["Missing Skills"]
    )

    if roadmap:

        for index, item in enumerate(roadmap):

            with st.expander(
                f"Week {index + 1}: Learn {item['Skill']}"
            ):

                for topic in item["Topics"]:

                    st.write(f"- {topic}")

    else:

        st.success(
            "You have all the listed skills for this role!"
        )

    # ---------------------------------
    # PDF REPORT DOWNLOAD
    # ---------------------------------

    st.divider()

    st.subheader("📥 Download Your Analysis Report")

    report = create_pdf_report(
        selected_job,
        detected_skills,
        roadmap
    )

    st.download_button(
        label="📄 Download PDF Report",
        data=report,
        file_name="Resume_Analysis_Report.pdf",
        mime="application/pdf"
    )

else:

    st.info("Please upload a PDF or DOCX resume to begin.")
