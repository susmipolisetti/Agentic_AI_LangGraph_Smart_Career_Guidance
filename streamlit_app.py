
import streamlit as st

from src.config import APP_TITLE, APP_SUBTITLE
from src.resume_parser import extract_text, clean_text
from src.workflow import build_workflow
from src.report_generator import build_report


st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🚀",
    layout="wide"
)

st.title(APP_TITLE)
st.caption(APP_SUBTITLE)

st.divider()

name = st.text_input("Enter Your Name")
target_role = st.text_input(
    "Target Career Role",
    placeholder="e.g. Software Engineer"
)

uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["pdf", "txt"]
)

manual_skills = st.text_area(
    "Or enter your skills manually",
    placeholder="Python, SQL, HTML, CSS, Git"
)

if st.button("Analyze Resume", type="primary"):

    if not name.strip():
        st.warning("Please enter your name.")

    elif uploaded_file is None and not manual_skills.strip():
        st.warning("Please upload a resume or enter your skills.")

    else:
        with st.spinner("Analyzing your career profile..."):

            resume_text = ""

            if uploaded_file is not None:
                resume_text = extract_text(uploaded_file)
                resume_text = clean_text(resume_text)

            if manual_skills.strip():
                resume_text += "\nSkills: " + manual_skills

            initial_state = {
                "name": name,
                "resume_text": resume_text,
                "target_role": target_role
            }

            workflow = build_workflow()
            result = workflow.invoke(initial_state)

        st.success("Analysis completed!")

        st.subheader("1. Skills Identified")
        st.write(result.get("skills", []))

        st.subheader("2. Skill Gaps")
        st.write(result.get("skill_gaps", []))

        st.subheader("3. Career Recommendations")
        st.write(result.get("recommendations", []))

        st.subheader("4. Learning Roadmap")
        st.write(result.get("roadmap", []))

        st.subheader("5. Job Matches")
        st.write(result.get("job_matches", []))

        report = build_report(result)

        st.download_button(
            label="Download Career Report",
            data=report,
            file_name="career_guidance_report.txt",
            mime="text/plain"
        )
