import streamlit as st

from src.config import APP_TITLE, APP_SUBTITLE, ROLE_REQUIREMENTS
from src.resume_parser import extract_text, clean_text
from src.workflow import build_workflow
from src.report_generator import build_report

st.set_page_config(page_title=APP_TITLE, page_icon="🧭", layout="wide")
st.title("🧭 " + APP_TITLE)
st.caption(APP_SUBTITLE)
st.info("This first version uses a transparent, rule-based skill catalogue and a LangGraph workflow. It does not send your resume to an external AI service.")

with st.sidebar:
    st.header("Candidate details")
    candidate_name = st.text_input("Your name")
    target_role = st.selectbox("Target career role", list(ROLE_REQUIREMENTS.keys()))
    st.caption("Choose the role you want to prepare for.")

uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "txt"])
manual_skills = st.text_input(
    "Or enter skills manually (comma-separated)",
    placeholder="Python, SQL, Git, HTML"
)

if st.button("Analyse my career profile", type="primary", use_container_width=True):
    resume_text = ""
    try:
        if uploaded_file is not None:
            resume_text = clean_text(extract_text(uploaded_file))
        if not resume_text and not manual_skills.strip():
            st.warning("Upload a PDF/TXT resume or enter your skills first.")
            st.stop()

        if manual_skills.strip():
            resume_text += "\nSkills: " + manual_skills.replace(",", ", ")

        initial_state = {
            "name": candidate_name.strip(),
            "resume_text": resume_text,
            "target_role": target_role,
        }
        with st.spinner("Analysing your profile..."):
            result = build_workflow().invoke(initial_state)

        st.session_state["career_result"] = result
        st.session_state["candidate_name"] = candidate_name.strip()
        st.session_state["target_role"] = target_role
        st.success("Analysis completed.")

    except ValueError as exc:
        st.error(str(exc))
    except Exception as exc:
        st.error(f"Something went wrong: {exc}")
        st.caption("Check that dependencies are installed and try again.")

result = st.session_state.get("career_result")
if result:
    st.divider()
    st.subheader("1. Skills detected")
    skills = result.get("skills", [])
    st.write(", ".join(skills) if skills else "No catalogue skills detected. Try entering skills manually or updating your resume's Skills section.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("2. Skill gaps")
        gaps = result.get("skill_gaps", [])
        st.write(", ".join(gaps) if gaps else "No gaps found in this checklist.")
    with col2:
        st.subheader("3. Career recommendations")
        for item in result.get("recommendations", []):
            st.write(f"**{item['role']}** — {item['match_percentage']}% match")

    st.subheader("4. Learning roadmap")
    for step in result.get("roadmap", []):
        with st.expander(f"Week {step['week']}: {step['focus']}", expanded=(step["week"] == 1)):
            for task in step["tasks"]:
                st.write("• " + task)

    st.subheader("5. Job-role matching")
    st.dataframe(
        [{
            "Job role": item["job_role"],
            "Match": f"{item['match_percentage']}%",
            "Missing skills": ", ".join(item["missing_skills"]) or "None"
        } for item in result.get("job_matches", [])],
        use_container_width=True,
        hide_index=True
    )

    report = build_report(
        st.session_state.get("candidate_name", ""),
        st.session_state.get("target_role", ""),
        result.get("skills", []),
        result.get("skill_gaps", []),
        result.get("recommendations", []),
        result.get("roadmap", []),
        result.get("job_matches", []),
    )
    st.download_button(
        "⬇️ Download career guidance report",
        data=report,
        file_name="career_guidance_report.md",
        mime="text/markdown",
        use_container_width=True
    )

st.divider()
st.caption("Tip: Resume parsing depends on selectable text. Scanned-image PDFs may need OCR, which is not included in this starter version.")
