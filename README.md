# Edu-Net: AI-Powered Adaptive Learning System

A fully working Django web app focused on adaptive learning logic.

## Implemented core features
- Adaptive knowledge graph with prerequisite-based content lock/unlock.
- Student and teacher dashboards.
- Quiz engine with topic tagging and automatic mastery updates.
- Risk-Radar probability score (heuristic model in `adaptive_engine/ml_models.py`).
- Weakness heatmap radar chart (Chart.js).
- XP gamification points.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Go to `http://127.0.0.1:8000/accounts/login/`.
