from dataclasses import dataclass
from typing import List


@dataclass
class Pipeline:
    id: str
    name: str
    owner: str
    status: str
    last_run: str
    row_count: int
    expected_row_count: int
    failed_checks: int
    recent_change: str
    notes: str


@dataclass
class IncidentSummary:
    pipeline_id: str
    pipeline_name: str
    status: str
    suspected_cause: str
    evidence: List[str]
    recommended_steps: List[str]
    priority: str


@dataclass
class Runbook:
    pipeline_id: str
    pipeline_name: str
    immediate_checks: List[str]
    remediation_steps: List[str]
    escalation_triggers: List[str]
    evidence_to_capture: List[str]
