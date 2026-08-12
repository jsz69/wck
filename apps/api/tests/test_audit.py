from app.services.audit import AuditService


def test_record_event_returns_immutable_audit_record():
    service = AuditService()

    event = service.record_event(
        event_type="task.created",
        actor_id="analyst-001",
        object_type="report_task",
        object_id="task-001",
        payload={"stock_code": "600519"},
    )

    assert event.event_type == "task.created"
    assert event.actor_id == "analyst-001"
    assert event.object_id == "task-001"
    assert event.payload == {"stock_code": "600519"}
    assert event.event_id.startswith("audit_")
