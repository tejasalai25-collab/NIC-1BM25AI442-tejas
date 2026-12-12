# SmartRail — Railway Scheduling Optimizer

SmartRail is an educational railway single-track scheduling simulator. It compares a Genetic Algorithm (GA) with a Firefly Algorithm (FA) to reduce train delays, waiting time, and timetable conflicts.

> **Research/demo data:** The corridor, train services, and timetable are illustrative. They are not an official Indian Railways timetable or operational railway-control system. Do not use this software for real-world train dispatching.

## Features
- Interactive six-station corridor and editable train timetable.
- Single-track headway and station occupancy validation.
- Side-by-side Genetic Algorithm and Firefly Algorithm optimization.
- Adjustable algorithm settings and reproducible random seeds.
- Delay, waiting, conflict, and completion-time metrics.
- Repeated-run comparison with descriptive statistics and a Mann–Whitney U test when SciPy is installed.
- Downloadable optimized timetable and experiment results as CSV.

## Run locally
Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Model overview
The demo corridor is Karwar → Asnoti → Loliem → Canacona → Balli → Madgaon. Each service is assigned a departure shift. The objective penalizes departure delay, waiting, headway violations, and total completion time. All values are configurable in the app.

## Algorithms
- **Genetic Algorithm:** tournament selection, one-point crossover, mutation, and elitism.
- **Firefly Algorithm:** brighter (lower-cost) solutions attract other solutions; randomized movement preserves exploration.

Both methods use the same objective function and constraints so their results can be compared fairly. Results depend on the selected seed and settings; no performance winner is guaranteed.

## Project structure
```
algorithms/       GA, FA, shared objective
railway/          corridor data and timetable validation
simulation/       experiment runner
analysis/         metrics and statistical comparison
visualization/    chart helpers
app.py            Streamlit application
tests/            automated tests
```

## Run tests
```bash
pytest -q
```

## Limitations
This is a student learning prototype. It simplifies railway operations: it does not model signalling systems, platform routing, rolling-stock constraints, crew duty, safety certification, or live railway data. Optimization output is illustrative only.

## License
This repository is an independently written educational implementation. Add a license only after choosing the terms under which you want others to reuse it.
