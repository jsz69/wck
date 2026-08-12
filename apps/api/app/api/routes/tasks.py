from fastapi import APIRouter

from app.schemas.common import StageName
from app.schemas.task import ConfirmStageRequest, CreateTaskRequest, ReportTask
from app.services.audit import AuditService
from app.services.workflow import WorkflowService

router = APIRouter(prefix="/tasks", tags=["tasks"])
workflow_service = WorkflowService(audit=AuditService())


@router.post("", response_model=ReportTask)
def create_task(request: CreateTaskRequest) -> ReportTask:
    return workflow_service.create_task(request.stock_code, request.actor_id)


@router.post("/{task_id}/stages/{stage}/confirm", response_model=ReportTask)
def confirm_stage(task_id: str, stage: StageName, request: ConfirmStageRequest) -> ReportTask:
    return workflow_service.confirm_stage(task_id, stage, request.actor_id)
