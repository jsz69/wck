from __future__ import annotations

from uuid import uuid4

from app.core.errors import DomainError
from app.schemas.common import AuditEventRecord, StageName, StageStatus
from app.schemas.task import ReportTask
from app.services.audit import AuditService

_STAGE_ORDER = [
    StageName.data_collection,
    StageName.metrics_calculation,
    StageName.valuation,
    StageName.investment_view,
    StageName.report_generation,
    StageName.compliance_review,
]


class WorkflowService:
    def __init__(self, audit: AuditService | None = None) -> None:
        self._audit = audit or AuditService()
        self._tasks: dict[str, ReportTask] = {}

    def create_task(self, stock_code: str, actor_id: str) -> ReportTask:
        task_id = f"task_{uuid4().hex}"
        stage_statuses = {stage: StageStatus.pending for stage in _STAGE_ORDER}
        stage_statuses[StageName.data_collection] = StageStatus.waiting_confirmation
        task = ReportTask(
            task_id=task_id,
            stock_code=stock_code,
            creator_id=actor_id,
            current_stage=StageName.data_collection,
            stage_statuses=stage_statuses,
            confirmed_stages=[],
        )
        self._tasks[task_id] = task
        self._audit.record_event(
            event_type="task.created",
            actor_id=actor_id,
            object_type="report_task",
            object_id=task_id,
            payload={"stock_code": stock_code},
        )
        return task

    def confirm_stage(self, task_id: str, stage: StageName, actor_id: str) -> ReportTask:
        task = self._get_task(task_id)
        if stage != task.current_stage:
            raise DomainError("stage.out_of_order", "当前阶段尚未轮到确认")
        if task.stage_statuses[stage] != StageStatus.waiting_confirmation:
            raise DomainError("stage.invalid_status", "当前阶段不允许确认")

        task.stage_statuses[stage] = StageStatus.confirmed
        if stage not in task.confirmed_stages:
            task.confirmed_stages.append(stage)

        next_stage = self._next_stage(stage)
        if next_stage is None:
            task.current_stage = stage
        else:
            task.current_stage = next_stage
            if task.stage_statuses[next_stage] == StageStatus.pending:
                task.stage_statuses[next_stage] = StageStatus.waiting_confirmation

        self._audit.record_event(
            event_type="stage.confirmed",
            actor_id=actor_id,
            object_type="report_task",
            object_id=task_id,
            payload={"stage": stage.value},
        )
        return task

    def _get_task(self, task_id: str) -> ReportTask:
        try:
            return self._tasks[task_id]
        except KeyError as error:
            raise DomainError("task.not_found", "任务不存在") from error

    def _next_stage(self, stage: StageName) -> StageName | None:
        index = _STAGE_ORDER.index(stage)
        if index + 1 >= len(_STAGE_ORDER):
            return None
        return _STAGE_ORDER[index + 1]
