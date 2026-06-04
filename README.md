# OpsPulse MVP

OpsPulse is a lightweight FastAPI web application prototype designed to support operational triage for data pipelines. It demonstrates a minimum viable product for an EPA work-based project: a dashboard, incident summary generator, and runbook guidance generator.

This prototype is intentionally read-only and uses sample operational metadata. It does not ingest real client data, credentials, production logs, or personal data.

## MVP features

1. **Pipeline health dashboard**
   - Displays selected pipelines with `OK`, `WARN`, or `FAIL` status.
   - Shows last run time, row count, failed checks, and current triage priority.

2. **Incident summary generator**
   - Produces a structured summary for a selected pipeline.
   - Shows suspected cause, supporting evidence, and recommended next actions.

3. **Runbook guidance generator**
   - Creates reusable support guidance from template-style logic.
   - Includes immediate checks, remediation steps, escalation triggers, and evidence to capture.

4. **Basic quality evidence**
   - Simple unit tests for the summary and runbook service functions.
   - A small architecture note and suggested screenshot list are included in `/docs`.

## Technology stack

- **Backend:** FastAPI
- **Frontend:** Jinja2 server-rendered templates
- **Storage:** SQLite database seeded from JSON fixture data
- **Testing:** pytest
- **Styling:** simple CSS

## Project structure

```text
OpsPulse_MVP/
├── app/
│   ├── data/
│   │   └── seed_pipelines.json
│   ├── services/
│   │   ├── runbook_service.py
│   │   └── summary_service.py
│   ├── static/
│   │   └── styles.css
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── incident_summary.html
│   │   └── runbook.html
│   ├── db.py
│   ├── main.py
│   └── models.py
├── docs/
│   ├── architecture.md
│   ├── evidence_checklist.md
│   └── evaluation_instruments.md
├── tests/
│   └── test_services.py
├── requirements.txt
└── README.md
```

## How to run locally

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
uvicorn app.main:app --reload
```

Open the application:

```text
http://127.0.0.1:8000
```

## Useful routes

| Route | Purpose |
|---|---|
| `/` | Pipeline dashboard |
| `/pipelines/{pipeline_id}/summary` | Incident summary page |
| `/pipelines/{pipeline_id}/runbook` | Runbook guidance page |
| `/api/pipelines` | JSON list of pipelines |
| `/api/pipelines/{pipeline_id}/summary` | JSON incident summary |
| `/api/pipelines/{pipeline_id}/runbook` | JSON runbook |
| `/health` | Application health endpoint |

Example pipeline IDs:

```text
sales_daily_ingest
apple_reporting_extract
customer_profile_sync
```

## How to run tests

```bash
pytest
```

## Evidence to capture for the report

Take screenshots of:

1. Dashboard page showing all pipelines.
2. Incident summary page for `apple_reporting_extract`.
3. Runbook guidance page for `apple_reporting_extract`.
4. Terminal showing the app running.
5. Terminal showing `pytest` passing.

Suggested captions are included in:

```text
docs/evidence_checklist.md
```

## Academic integrity note

The sample data in this prototype is fictional and should be described as **demonstration data** or **seed data**, not as survey/interview results or live operational evidence. The evaluation instruments in `/docs/evaluation_instruments.md` are proposed instruments for future participant evaluation.
