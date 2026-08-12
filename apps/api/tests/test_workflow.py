import pytest

from app.core.errors import DomainError
from app.schemas.common import StageName, StageStatus
from app.services.audit import AuditService
from app.services.workflow import WorkflowService


def test_create_task_starts_at_data_collection_waiting_confirmation():
    service = WorkflowService(audit=AuditService())

    task = service.create_task(stock_code="600519", actor_id="analyst-001")

    assert task.stock_code == "600519"
    assert task.current_stage == StageName.data_collection
    assert task.stage_statuses[StageName.data_collection] == StageStatus.waiting_confirmation


def test_cannot_confirm_valuation_before_metrics():
    service = WorkflowService(audit=AuditService())
    task = service.create_task(stock_code="600519", actor_id="analyst-001")

    with pytest.raises(DomainError) as error:
        service.confirm_stage(task.task_id, StageName.valuation, "analyst-001")

    assert error.value.code == "stage.out_of_order"
