from __future__ import annotations

from pydantic import BaseModel, Field

from app.schemas.common import StageName, StageStatus


class CreateTaskRequest(BaseModel):
    stock_code: str
    actor_id: str


class ConfirmStageRequest(BaseModel):
    actor_id: str


class ReportTask(BaseModel):
    task_id: str
    stock_code: str
    creator_id: str
    current_stage: StageName
    stage_statuses: dict[StageName, StageStatus] = Field(default_factory=dict)
    confirmed_stages: list[StageName] = Field(default_factory=list)
