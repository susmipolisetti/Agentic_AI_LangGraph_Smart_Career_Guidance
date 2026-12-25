def build_report(result):

    report = f"""
SMART CAREER GUIDANCE REPORT

Name: {result.get('name', 'User')}

SKILLS IDENTIFIED:
{', '.join(result.get('skills', []))}

SKILL GAPS:
{', '.join(result.get('skill_gaps', []))}

CAREER RECOMMENDATIONS:
{', '.join(result.get('recommendations', []))}

LEARNING ROADMAP:
"""

    for index, step in enumerate(result.get("roadmap", []), 1):
        report += f"{index}. {step}\n"

    report += "\nJOB MATCHES:\n"

    for job in result.get("job_matches", []):
        report += f"- {job}\n"

    return report
