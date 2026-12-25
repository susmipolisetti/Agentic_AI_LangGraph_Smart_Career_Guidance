
import streamlit as st

from resume_parser import parse_resume
from workflow import (
    ResumeAnalysisAgent,
    SkillGapAgent,
    CareerRecommendationAgent,
    LearningRoadmapAgent,
    JobMatchingAgent,
)
from report_generator import generate_report

st.set_page_config(
    page_title="Smart Career Guidance Agent",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Smart Career Guidance Agent")
st.caption("AI-Based Resume Analysis and Career Guidance")

name = st.text_input("Enter Your Name")
education = st.text_input("Enter Your Qualification")
skills_input = st.text_area("Enter Your Skills (comma separated)")

if st.button("Analyze Resume", type="primary"):

    if not name.strip():
        st.warning("Please enter your name.")

    elif not skills_input.strip():
        st.warning("Please enter your skills.")

    else:
        import re

        skills = [
            skill.strip()
            for skill in re.split(r"[,\n]+", skills_input)
            if skill.strip()
        ]

        resume_data = parse_resume(name, education, skills)

        analysis = ResumeAnalysisAgent().analyze_resume(resume_data)
        missing_skills = SkillGapAgent().find_skill_gap(skills)
        career = CareerRecommendationAgent().recommend(skills)
        roadmap = LearningRoadmapAgent().generate()
        jobs = JobMatchingAgent().suggest_jobs()

        result = {
            "career": career,
            "missing_skills": missing_skills,
            "roadmap": roadmap,
            "jobs": jobs,
        }

        st.success("Analysis Completed!")

        st.subheader("Resume Analysis")
        st.write(analysis)

        st.subheader("Recommended Career")
        st.write(career)

        st.subheader("Missing Skills")
        for skill in missing_skills:
            st.write("-", skill)

        st.subheader("Learning Roadmap")
        for step in roadmap:
            st.write("-", step)

        st.subheader("Suggested Jobs")
        for job in jobs:
            st.write("-", job)

        generate_report(result)
