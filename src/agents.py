class ResumeAnalysisAgent:
    def analyze_resume(self, resume_data):
        text = resume_data.get("resume_text", "").lower()

        known_skills = [
            "python", "java", "sql", "html", "css",
            "javascript", "git", "github",
            "machine learning", "data structures",
            "algorithms", "excel", "statistics"
        ]

        skills = [
            skill.title()
            for skill in known_skills
            if skill in text
        ]

        return {
            "skills": skills,
            "education": resume_data.get("education", "")
        }


class SkillGapAgent:
    def find_skill_gap(self, skills):
        required = [
            "Python", "SQL", "Git",
            "Data Structures", "Communication"
        ]

        existing = [skill.lower() for skill in skills]

        return [
            skill for skill in required
            if skill.lower() not in existing
        ]


class CareerRecommendationAgent:
    def recommend(self, skills):
        if "Python" in skills:
            return "AI / Machine Learning Engineer"
        elif "Java" in skills:
            return "Java Full Stack Developer"
        elif "SQL" in skills:
            return "Data Analyst"

        return "Software Engineer"


class LearningRoadmapAgent:
    def generate(self):
        return [
            "Strengthen programming fundamentals",
            "Practice Data Structures and Algorithms",
            "Learn SQL and DBMS",
            "Build practical projects",
            "Practice technical interviews",
            "Apply for suitable jobs"
        ]


class JobMatchingAgent:
    def suggest_jobs(self):
        return [
            "Graduate Software Engineer",
            "Junior Python Developer",
            "Associate Software Engineer"
        ]
