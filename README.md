
# Experiment-04: Agile Model (Incremental & Iterative Development)

**AIM:** Develop a software project using the Agile model, demonstrating short sprints, iterative improvement, continuous testing, and feedback.

---

## ✅ Step-by-step Procedure (macOS)

### 1) Requirement Gathering
- Define the minimum feature set: predict temperature from a simple mathematical model.
- Identify future increments: add humidity and pressure; then add a visualization dashboard; finally add validation and edge-case handling.

### 2) Set Up Your Project (Terminal on macOS)
```bash
# Open Terminal, then:
mkdir -p ~/Agile-Model-Weather-Experiment
cd ~/Agile-Model-Weather-Experiment

# (Optional) Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3) Iteration Planning
- **Sprint 1 (MVP):** Temperature prediction only.
- **Sprint 2:** Add humidity and pressure predictions.
- **Sprint 3:** Add a simple visualization dashboard.
- **Sprint 4 (Optimization):** Input validation, edge-case warnings, basic tests, and CLI.

### 4) Design & Development (Incremental)
- Implement each sprint as a separate runnable Python file: `sprint1.py`, `sprint2.py`, `sprint3.py`, `sprint4.py`.

### 5) Testing (Continuous)
- After each sprint, run the script with several inputs (e.g., `x = 0, 1, 2, 10`) to verify plausible outputs.
- In Sprint 4, use the included smoke tests.

### 6) Feedback
- After each sprint, share results/plots with your stakeholder, capture feedback, and tweak formulas or ranges.

### 7) Delivery
- When Sprint 4 is stable, tag the version and publish to GitHub (optional instructions below).

---

## 🧪 How to Run

```bash
# From project folder (with venv activated if you created one)
python3 sprint1.py
python3 sprint2.py
python3 sprint3.py
python3 sprint4.py           # final optimized version; accepts -x/--x

# Example with CLI flag (Sprint 4)
python3 sprint4.py -x 12
```

---

## 🌱 Sprints Overview

### Sprint 1 — Build MVP (Temperature Prediction)
- Implements a quadratic toy model for temperature vs time step `x`.
- Focus: smallest working software + input/output.

### Sprint 2 — Integrate Humidity & Pressure
- Adds simple models for humidity and pressure.
- Focus: incremental features + combined output.

### Sprint 3 — Visualization Dashboard
- Draws three simple charts (Temperature, Humidity, Pressure) vs time (x = 0…10).
- Focus: user feedback via visuals.

### Sprint 4 — Optimize & Edge Case Testing
- Adds: input validation, warning if x is outside [0, 100], CLI argument support, and smoke tests.
- Focus: robustness, maintainability.

---

## 🧰 Git (macOS) — Step-by-step

```bash
# 1) Initialize Git in this project
cd ~/Agile-Model-Weather-Experiment
git init

# 2) (Optional) Configure Git identity once per machine
git config --global user.name "Your Name"
git config --global user.email "you@example.com"

# 3) Stage and commit
git add .
git commit -m "Agile Model: sprints 1–4, docs, and tooling"

# 4) Create a new GitHub repo (in browser), then connect it:
git branch -M main
git remote add origin https://github.com/<YourUserName>/Agile-Model-Weather-Experiment.git

# 5) Push
git push -u origin main
```

> Tip: Replace `<YourUserName>` with your actual GitHub username.

---

## 📦 Files in this Project

- `sprint1.py` — MVP temperature prediction
- `sprint2.py` — Temperature + Humidity + Pressure
- `sprint3.py` — Visualization charts (requires `matplotlib`)
- `sprint4.py` — Final optimized script with validation & CLI
- `requirements.txt` — Python dependencies
- `run.sh` — Convenience launcher (macOS / Linux)
- `.gitignore` — Common Python ignores
- `README.md` — This guide

---

## 📜 Result / Conclusion

The Agile model was implemented in four incremental sprints, providing:
- Faster feedback through runnable increments and charts,
- Continuous testing and validation,
- A maintainable codebase ready for versioning and deployment.
