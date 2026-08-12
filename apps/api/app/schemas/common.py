from enum import StrEnum

from pydantic import BaseModel, Field


class Role(StrEnum):
    analyst = "analyst"
    compliance_reviewer = "compliance_reviewer"


class StageName(StrEnum):
    data_collection = "data_collection"
    metrics_calculation = "metrics_calculation"
    valuation = "valuation"
    investment_view = "investment_view"
    report_generation = "report_generation"
    compliance_review = "compliance_review"


class StageStatus(StrEnum):
    pending = "pending"
    running = "running"
    waiting_confirmation = "waiting_confirmation"
    confirmed = "confirmed"
    failed = "failed"
    rejected = "rejected"
    completed = "completed"


class AuditEventRecord(BaseModel):
    event_id: str
    event_type: str
    actor_id: str
    object_type: str
    object_id: str
    payload: dict = Field(default_factory=dict)
