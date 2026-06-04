from dataclasses import asdict

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.db import get_pipeline, initialise_database, list_pipelines
from app.services.runbook_service import build_runbook
from app.services.summary_service import build_incident_summary, calculate_row_count_variance_percentage

app = FastAPI(
    title="OpsPulse",
    description="MVP prototype for pipeline operations diagnostics and runbook guidance.",
    version="0.1.0",
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")


@app.on_event("startup")
def startup() -> None:
    initialise_database()


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "OpsPulse MVP"}


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    pipelines = list_pipelines()
    dashboard_items = [
        {
            "pipeline": pipeline,
            "variance": calculate_row_count_variance_percentage(pipeline),
        }
        for pipeline in pipelines
    ]
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "items": dashboard_items,
        },
    )


@app.get("/pipelines/{pipeline_id}/summary", response_class=HTMLResponse)
def incident_summary_page(request: Request, pipeline_id: str):
    pipeline = get_pipeline(pipeline_id)
    if pipeline is None:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    summary = build_incident_summary(pipeline)

    return templates.TemplateResponse(
        "incident_summary.html",
        {
            "request": request,
            "pipeline": pipeline,
            "summary": summary,
        },
    )


@app.get("/pipelines/{pipeline_id}/runbook", response_class=HTMLResponse)
def runbook_page(request: Request, pipeline_id: str):
    pipeline = get_pipeline(pipeline_id)
    if pipeline is None:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    runbook = build_runbook(pipeline)

    return templates.TemplateResponse(
        "runbook.html",
        {
            "request": request,
            "pipeline": pipeline,
            "runbook": runbook,
        },
    )


@app.get("/api/pipelines")
def api_pipelines() -> list[dict]:
    return [asdict(pipeline) for pipeline in list_pipelines()]


@app.get("/api/pipelines/{pipeline_id}/summary")
def api_incident_summary(pipeline_id: str) -> dict:
    pipeline = get_pipeline(pipeline_id)
    if pipeline is None:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    return asdict(build_incident_summary(pipeline))


@app.get("/api/pipelines/{pipeline_id}/runbook")
def api_runbook(pipeline_id: str) -> dict:
    pipeline = get_pipeline(pipeline_id)
    if pipeline is None:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    return asdict(build_runbook(pipeline))
