from app.models import Pipeline
from app.services.runbook_service import build_runbook
from app.services.summary_service import (
    build_incident_summary,
    calculate_row_count_variance_percentage,
    infer_priority,
)


def sample_pipeline(status="WARN", row_count=80, expected_row_count=100, failed_checks=1):
    return Pipeline(
        id="test_pipeline",
        name="Test Pipeline",
        owner="Test Team",
        status=status,
        last_run="2026-06-04 06:00",
        row_count=row_count,
        expected_row_count=expected_row_count,
        failed_checks=failed_checks,
        recent_change="Test change",
        notes="Test notes",
    )


def test_variance_calculation():
    pipeline = sample_pipeline(row_count=80, expected_row_count=100)
    assert calculate_row_count_variance_percentage(pipeline) == -20.0


def test_priority_high_for_failed_pipeline():
    pipeline = sample_pipeline(status="FAIL", failed_checks=3)
    assert infer_priority(pipeline) == "High"


def test_incident_summary_contains_recommended_steps():
    pipeline = sample_pipeline()
    summary = build_incident_summary(pipeline)
    assert summary.pipeline_name == "Test Pipeline"
    assert len(summary.recommended_steps) >= 3
    assert "Row count" in " ".join(summary.evidence)


def test_runbook_contains_escalation_guidance():
    pipeline = sample_pipeline()
    runbook = build_runbook(pipeline)
    assert runbook.pipeline_name == "Test Pipeline"
    assert len(runbook.immediate_checks) >= 3
    assert any("escalat" in item.lower() or "impact" in item.lower() for item in runbook.escalation_triggers)
