from fastapi import APIRouter
from pydantic import BaseModel

from app.services.audit import AuditService
from app.services.compliance import ComplianceReviewRecord, ComplianceService

router = APIRouter(prefix="/compliance", tags=["compliance"])
_service = ComplianceService(AuditService())


class ReviewRequest(BaseModel):
    reviewer_id: str
    decision: str
    comment: str


@router.post("/reports/{report_id}/review", response_model=ComplianceReviewRecord)
def review_report(report_id: str, request: ReviewRequest) -> ComplianceReviewRecord:
    return _service.review(report_id, request.reviewer_id, request.decision, request.comment)
