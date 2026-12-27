import json
import random
from datetime import datetime, timedelta
from pathlib import Path

N_CANDIDATES, N_JOBS, N_APPS = 300, 60, 1200  # N_JOBS task se confirm karein
SKILLS = ["Python", "python ", "SQL", "Node.js", "NodeJS", "FastAPI",
          "scikit-learn", "React", "Excel", "Docker"]
CITIES = ["Lahore", "Karachi", "Islamabad", "Rawalpindi", "Peshawar"]
TITLES = ["Data Analyst", "ML Engineer", "Backend Developer"]
START = datetime(2026, 1, 1)  # fixed date, datetime.now() nahi


def random_time(rng):
    return (START + timedelta(minutes=rng.randrange(180 * 24 * 60))).isoformat()


def generate_dataset(seed=42):
    rng = random.Random(seed)
    candidates, jobs, apps = [], [], []

    for i in range(1, N_CANDIDATES + 1):
        years = rng.choice([0, 0, 1, 2, 3, 5])  # 0 = fresh grad
        skills = rng.sample(SKILLS, rng.randint(1, 2 if years == 0 else 6))
        candidates.append({
            "candidate_id": i, "city": rng.choice(CITIES), "years_exp": years,
            "raw_skills": skills,
            "resume_text": f"{years} years experience. Skills: {', '.join(skills)}",
        })

    for i in range(1, N_JOBS + 1):
        picked = rng.sample(SKILLS, 5)
        jobs.append({
            "job_id": i, "title": rng.choice(TITLES),
            "required_skills": picked[:3], "preferred_skills": picked[3:],
            "created_at": random_time(rng),
        })

    for _ in range(N_APPS):
        apps.append({
            "candidate_id": rng.randint(1, N_CANDIDATES),
            "job_id": rng.randint(1, N_JOBS),
            "applied_at": random_time(rng),
            "shortlisted": int(rng.random() < 0.25),
        })

    return {"candidates": candidates, "jobs": jobs, "applications": apps}


def save(data, folder="data/synthetic"):
    Path(folder).mkdir(parents=True, exist_ok=True)
    for name, rows in data.items():
        with open(Path(folder) / f"{name}.jsonl", "w", encoding="utf-8", newline="\n") as f:
            for row in rows:
                f.write(json.dumps(row) + "\n")


if __name__ == "__main__":
    save(generate_dataset())
    print("Data ban gaya!")