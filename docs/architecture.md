# OpsPulse MVP Architecture

## Architecture overview

```mermaid
flowchart LR
    User[Engineer / Support User] --> UI[Jinja2 Web Pages]
    UI --> API[FastAPI Routes]
    API --> Services[Summary and Runbook Services]
    Services --> DB[(SQLite Database)]
    DB --> Seed[Seed JSON Fixture]
```

## Design rationale

The MVP uses a simple server-rendered architecture because the goal is to demonstrate a working supportability concept quickly, not to build an enterprise-scale platform. FastAPI provides clear routing and JSON endpoints, Jinja2 keeps the user interface simple, and SQLite gives enough persistence for prototype demonstration without requiring cloud infrastructure or database administration.

The MVP avoids production integrations because real monitoring tools, logs and client systems would introduce access, security and dependency risks. Instead, seed data is used to demonstrate how operational signals can be consolidated into dashboard, summary and runbook outputs.

## Out-of-scope for MVP

- Enterprise SSO and full RBAC.
- Live production monitoring integrations.
- Automated ticket creation.
- Live log ingestion.
- Deployment to a production environment.
- Use of real client or personal data.

## Suggested report figure captions

- **Figure 4.1 – OpsPulse MVP architecture overview.**
- **Figure 4.2 – OpsPulse user workflow from dashboard to incident summary and runbook guidance.**
- **Figure 4.3 – OpsPulse dashboard displaying fictional pipeline health signals.**
- **Figure 4.4 – Incident summary output for the Apple Reporting Extract pipeline.**
- **Figure 4.5 – Generated runbook guidance for repeatable triage.**
- **Figure 4.6 – Unit test output showing core service logic validation.**
