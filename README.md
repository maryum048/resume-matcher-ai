# Resume Matcher AI
Seeded synthetic data for a resume-to-job matching project.

## Setup (Windows)
1. `python -m venv .venv` then `.venv\Scripts\activate`
2. `pip install -r requirements.txt`
3. `python src\matcher\data_gen.py` then `python -m pytest`

## Output
300 candidates, 60 jobs, 1200 applications in `data/synthetic/`