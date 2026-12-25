from typing import TypedDict, List

from langgraph.graph import StateGraph, START, END

from src.config import ROLE_REQUIREMENTS


class CareerState(TypedDict):
    name: str
    resume_text: str
    target_role: str
    skills: List[str]
    skill_gaps: List[str]
    recommendations: List[str]
    roadmap: List[str]
    job_matches: List[str]


def analyze_resume(state: CareerState):
    text = state["resume_text"].lower()

    known_skills = [
        "python", "java", "sql", "html", "css",
        "javascript", "git", "github",
        "machine learning", "data structures",
        "algorithms", "excel", "statistics",
        "problem solving"
    ]

    skills = [
        skill.title()
        for skill in known_skills
        if skill in text
    ]

    return {"skills": skills}


def identify_skill_gaps(state: CareerState):
    role = state.get("target_role", "Software Engineer")

    required = ROLE_REQUIREMENTS.get(
        role, ROLE_REQUIREMENTS["Software Engineer"]
    )

    existing = [skill.lower() for skill in state["skills"]]

    missing = [
        skill for skill in required
        if skill.lower() not in existing
    ]

    return {"skill_gaps": missing}


def recommend_career(state: CareerState):
    skills = state["skills"]

    recommendations = []

    if any(s in skills for s in ["Python", "Machine Learning"]):
        recommendations.append("AI / ML Engineer")

    if "Java" in skills:
        recommendations.append("Java Full Stack Developer")

    if "SQL" in skills:
        recommendations.append("Data Analyst")

    if not recommendations:
        recommendations.append("Software Engineer")

    return {"recommendations": recommendations}


def generate_roadmap(state: CareerState):
    roadmap = [
        "Strengthen programming fundamentals",
        "Practice Data Structures and Algorithms",
        "Learn SQL and DBMS",
        "Build practical projects",
        "Practice aptitude and technical interviews",
        "Prepare your resume and apply for jobs"
    ]

    return {"roadmap": roadmap}


def match_jobs(state: CareerState):
    role = state.get("target_role", "").strip()

    if role:
        jobs = [role, "Graduate Software Engineer"]
    else:
        jobs = ["Software Engineer", "Graduate Software Engineer"]

    return {"job_matches": jobs}


def build_workflow():
    graph = StateGraph(CareerState)

    graph.add_node("analyze_resume", analyze_resume)
    graph.add_node("identify_skill_gaps", identify_skill_gaps)
    graph.add_node("recommend_career", recommend_career)
    graph.add_node("generate_roadmap", generate_roadmap)
    graph.add_node("match_jobs", match_jobs)

    graph.add_edge(START, "analyze_resume")
    graph.add_edge("analyze_resume", "identify_skill_gaps")
    graph.add_edge("identify_skill_gaps", "recommend_career")
    graph.add_edge("recommend_career", "generate_roadmap")
    graph.add_edge("generate_roadmap", "match_jobs")
    graph.add_edge("match_jobs", END)

    return graph.compile()
