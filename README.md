---
title: SmartLender
emoji: 🏦
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
---

# Smart Lender

An explainable, human-in-the-loop credit review assistant. The existing ML model supplies a non-binding signal; the review agent turns it into an evidence checklist and requires a human reviewer to make every lending decision.

## Hackathon update: SmartLender Review Agent

The app now frames the model as decision support rather than an automated approval engine. After an applicant profile is submitted, it produces a reviewer brief with a model signal, affordability and evidence checks, and an explicit human-review handoff. It must not be used to make real lending decisions.

## Team
- Mohammed Yaseen Shaik (Team Lead)
- Atte Archana
- Durgam Jyothrimai
- Kaparajulagari Pushparaju
- Boys Sai Yaswanth

## Folder Structure
- `1-4` — Ideation, requirement analysis, design & planning documentation (PDFs)
- `5.Project Development Phase` — All actual code: dataset, notebook, trained model, Flask app
- `6-8` — Testing, documentation, and demonstration deliverables
- `docs` — ER Diagram, Project Flow, and Architecture references

## Best Model
XGBoost — Test Accuracy: 84.0%

## How to Run
```
cd "5.Project Development Phase"
pip install -r requirements.txt
python app.py
```
