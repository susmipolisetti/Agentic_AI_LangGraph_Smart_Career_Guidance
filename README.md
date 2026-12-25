# Smart Career Guidance Agent

A Python-based career guidance application built using **Python and Streamlit**. It analyzes user-provided skills and provides career recommendations, skill-gap identification, learning roadmaps, and suggested job roles.

## Features

- Enter personal and educational details.
- Add technical skills using comma-separated or newline-separated input.
- Identify existing skills.
- Find missing skills based on predefined requirements.
- Recommend suitable career paths.
- Generate a learning roadmap.
- Suggest relevant entry-level job roles.
- Display results through an interactive Streamlit interface.

## Technologies Used

- Python
- Streamlit
- Git and GitHub

## Project Structure

```text
Agentic_AI_LangGraph_Smart_Career_Guidance/
├── streamlit_app.py
├── app.py
├── agents.py
├── workflow.py
├── resume_parser.py
├── job_matcher.py
├── report_generator.py
├── career_dataset.csv
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/susmipolisetti/Agentic_AI_LangGraph_Smart_Career_Guidance.git
```

### 2. Open the project folder

Open the extracted project folder in VS Code.

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Run the application

```bash
py -m streamlit run streamlit_app.py
```

### 5. Open in browser

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## How It Works

1. Enter your name and educational qualification.
2. Enter your technical skills.
3. Click **Analyze Resume**.
4. View your career recommendation.
5. Review missing skills.
6. Explore the learning roadmap and suggested jobs.

## Current Scope

This version uses predefined rules and skill requirements for career recommendations. It is a beginner-friendly prototype and does not currently provide live job listings or external AI-powered analysis.

## Future Improvements

- Resume PDF parsing.
- Advanced LangGraph workflow integration.
- AI-powered career recommendations.
- Improved job matching.
- Downloadable career reports.

## Author

**Susmitha Polisetty**

GitHub: https://github.com/susmipolisetty
