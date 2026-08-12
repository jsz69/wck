from uuid import uuid4

from app.schemas.common import AuditEventRecord


class AuditService:
    def __init__(self) -> None:
        self._events: list[AuditEventRecord] = []

    def record_event(
        self,
        event_type: str,
        actor_id: str,
        object_type: str,
        object_id: str,
        payload: dict,
    ) -> AuditEventRecord:
        event = AuditEventRecord(
            event_id=f"audit_{uuid4().hex}",
            event_type=event_type,
            actor_id=actor_id,
            object_type=object_type,
            object_id=object_id,
            payload=payload,
        )
        self._events.append(event)
        return event

    def list_events(self) -> list[AuditEventRecord]:
        return list(self._events)
