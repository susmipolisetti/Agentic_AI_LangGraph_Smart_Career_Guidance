# Smart Career Guidance Agent

A beginner-friendly resume-based career guidance application built with **Python, Streamlit, and LangGraph**.

## Features

- Upload a selectable-text PDF or TXT resume.
- Detect skills from a configurable skill catalogue.
- Compare skills with the requirements of a selected target role.
- Recommend career paths using transparent match percentages.
- Generate a week-by-week learning roadmap.
- Compare the candidate profile with a small set of sample job-role requirements.
- Download a career guidance report in Markdown format.
- Run the workflow as connected LangGraph nodes.

## Important scope note

This version is a **rule-based prototype**. LangGraph manages the workflow, while skill extraction and recommendations use rules and a small editable catalogue. It does not currently call Gemini/OpenAI, browse live job listings, or guarantee job eligibility. The match percentages are indicative only.

## Project structure

```text
Smart_Career_Guidance_Agent/
├── streamlit_app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── resume_parser.py
│   ├── skill_analyzer.py
│   ├── career_recommender.py
│   ├── roadmap.py
│   ├── job_matcher.py
│   ├── report_generator.py
│   └── workflow.py
└── tests/
    └── test_core.py
```

## Run locally in VS Code

### 1. Download and extract

Download this repository as a ZIP file from GitHub and extract it. Open the extracted `Smart_Career_Guidance_Agent` folder in VS Code.

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\\Scripts\\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Start the application

```bash
streamlit run streamlit_app.py
```

Streamlit will print a local address. Open that address in your browser.

### 5. Run the basic tests

```bash
python -m unittest discover -s tests -v
```

## Upload to GitHub

1. Create a new GitHub repository.
2. Extract this ZIP file.
3. Upload the **contents inside** `Smart_Career_Guidance_Agent` to the repository (including the `src` and `tests` folders).
4. Commit the files.
5. Do not upload `.env`, `.venv`, or personal resumes.

## Customizing the skill catalogue

Edit `SKILL_CATALOG` and `ROLE_REQUIREMENTS` in `src/config.py`. Add skills and role requirements that are relevant to the roles you want to support.

## Current limitations

- Scanned-image PDFs are not OCR-processed.
- Skill detection is catalogue/keyword based; it can miss synonyms and context.
- Job-role requirements are sample data, not live company vacancies.
- Match percentages are not hiring probabilities.
- No external LLM or API integration is included in this version.

## Privacy

Resume text is processed by this local application and is not intentionally sent to an external AI service in this version. Avoid uploading other people's personal documents. Keep future API keys private and never commit them to GitHub.
