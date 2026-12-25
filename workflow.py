from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END

from agents import (
    ResumeAnalysisAgent,
    SkillGapAgent,
    CareerRecommendationAgent,
    LearningRoadmapAgent,
    JobMatchingAgent
)


class CareerState(TypedDict):
    resume_data: dict
    skills: List[str]
    education: str
    missing_skills: List[str]
    career: str
    roadmap: List[str]
    jobs: List[str]


def analyze_resume(state: CareerState):
    result = ResumeAnalysisAgent().analyze_resume(
        state["resume_data"]
    )
    return result


def analyze_skill_gap(state: CareerState):
    missing = SkillGapAgent().find_skill_gap(
        state["skills"]
    )
    return {"missing_skills": missing}


def recommend_career(state: CareerState):
    career = CareerRecommendationAgent().recommend(
        state["skills"]
    )
    return {"career": career}


def generate_roadmap(state: CareerState):
    roadmap = LearningRoadmapAgent().generate()
    return {"roadmap": roadmap}


def match_jobs(state: CareerState):
    jobs = JobMatchingAgent().suggest_jobs()
    return {"jobs": jobs}


def build_workflow():
    graph = StateGraph(CareerState)

    graph.add_node("resume_analysis", analyze_resume)
    graph.add_node("skill_gap", analyze_skill_gap)
    graph.add_node("career_recommendation", recommend_career)
    graph.add_node("learning_roadmap", generate_roadmap)
    graph.add_node("job_matching", match_jobs)

    graph.add_edge(START, "resume_analysis")
    graph.add_edge("resume_analysis", "skill_gap")
    graph.add_edge("skill_gap", "career_recommendation")
    graph.add_edge("career_recommendation", "learning_roadmap")
    graph.add_edge("learning_roadmap", "job_matching")
    graph.add_edge("job_matching", END)

    return graph.compile()
