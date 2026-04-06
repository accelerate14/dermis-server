# Dermis AI – Backend Service

## Overview

Dermis AI is a real-time operator guidance system designed to improve dermis graft yield by standardizing best-practice techniques during tissue splitting.

This repository contains the **backend inference service** responsible for:

* Reading live PLC data from the Historian database
* Evaluating technique rules in real time
* Serving recommendations via APIs and WebSockets
* Logging outcomes for analytics and model retraining

The system follows a **hybrid architecture**:

* **Phase 1 (Live):** Deterministic rule engine (no ML dependency)
* **Phase 2:** ML-enhanced guidance (probability + counterfactual recommendations)

---

## Key Features

### 🔹 Real-Time Rule Engine

Evaluates three critical technique rules every 2–3 seconds:

1. Middle Split Attempt
2. Feed Speed Control
3. Blade Depth Management

### 🔹 Live Recommendations

* Actionable operator guidance via WebSocket
* Sub-200ms end-to-end latency
* Graceful degradation (works without ML)

### 🔹 Starting Settings Engine

* First cut depth (lookup table)
* Blade target (formula-based)
* Feed speed recommendations

### 🔹 Episode Tracking

* Detects episode lifecycle (start → end)
* Tracks cumulative metrics per episode

### 🔹 Blade Age Tracking

* Persistent counter across sessions
* Warning thresholds for blade replacement

### 🔹 Outcome Logging

* Stores completed episodes in SQLite
* Captures compliance + outcomes for analysis

### 🔹 ML Integration (Phase 2)

* Guidance model (LightGBM)
* Counterfactual recommendation engine
* Feature builder from live event stream

---

## System Architecture

```
PLC → Historian DB → SQL Poller → Rule Engine → FastAPI Service → WebSocket → Dashboard
                                         ↓
                                   (Phase 2)
                                 ML Models Layer
```

---

## Tech Stack

* **Backend Framework:** FastAPI
* **Language:** Python 3.10+
* **Database (Runtime):** SQL Server (Historian)
* **Local Storage:** SQLite
* **Realtime Communication:** WebSockets
* **ML (Phase 2):** LightGBM, scikit-learn
* **Config Management:** YAML

---

## Project Structure

```
dermis-server/
│── app/
│   ├── api/                # REST + WebSocket endpoints
│   ├── core/               # Config, settings
│   ├── services/
│   │   ├── sql_poller.py   # Reads PLC data
│   │   ├── rule_engine.py  # Core rule evaluation
│   │   ├── episode_tracker.py
│   │   ├── blade_tracker.py
│   │   ├── model_runner.py # (Phase 2)
│   ├── models/             # ML model files (.pkl)
│   ├── schemas/            # Pydantic schemas
│   └── utils/
│
│── config/
│   └── rules.yaml          # All thresholds/configs
│
│── data/
│   └── logs.db             # SQLite outcome logs
│
│── tests/
│
│── main.py                 # Entry point
│── requirements.txt
│── README.md
```

---

## Getting Started

### 1. Clone the repo

```bash
git clone <repo-url>
cd dermis-server
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the server

```bash
uvicorn main:app --reload
```

---

## Configuration

All thresholds and rules are **config-driven** (no hardcoding).

Edit:

```
config/rules.yaml
```

Example:

```yaml
feed_speed:
  max: 1.5

blade_depth:
  target: 0.7

blade_age:
  warning: 16
  critical: 25
```

---

## API Endpoints

### 🔹 REST

* `GET /health` → Service health check
* `GET /settings` → Starting settings
* `GET /blade-age` → Current blade status

### 🔹 WebSocket

* `/ws/live` → Real-time recommendations stream

---

## Performance Targets

| Metric          | Target  |
| --------------- | ------- |
| Latency         | < 200ms |
| Rule evaluation | ~1ms    |
| Uptime          | ≥ 99.5% |
| Poll interval   | 2–3 sec |

---

## Graceful Degradation

The system is designed to **never fail completely**:

* If ML fails → Rule engine continues
* If DB disconnects → Last known state + warning
* If WebSocket drops → Auto-reconnect

---

## Development Guidelines

* No hardcoded thresholds → use `rules.yaml`
* Maintain stateless rule engine
* 100% unit test coverage for rule logic
* Follow temporal validation for ML models
* Keep latency under budget

---

## Roadmap

### ✅ Phase 1 (Current)

* Rule engine live
* Real-time dashboard support
* Episode tracking
* Blade tracking

### 🔜 Phase 2

* Guidance model integration
* Counterfactual recommendations
* Probability scoring

### 🔜 Phase 3

* Shadow validation
* Model retraining
* Production handover

---

## Contributors

* Durva – ML/AI Engineering & Architecture
* Shivansh – Backend Engineering
* Aslam – Frontend Engineering
* Project Manager – Delivery & Coordination

---

## License

Proprietary – Internal Use Only

---

## Notes

This system is designed for **real-time industrial decision support**, where reliability and interpretability are prioritized over model complexity.

The rule engine is the foundation; ML is an enhancement—not a dependency.
