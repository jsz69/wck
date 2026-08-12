from __future__ import annotations

import re

from pydantic import BaseModel

from app.schemas.report import ReportArtifact
from app.services.audit import AuditService
from app.services.model_gateway import RESTRICTED_PATTERNS


class ComplianceIssue(BaseModel):
    code: str
    severity: str
    message: str


class CompliancePrecheckResult(BaseModel):
    report_id: str
    can_submit: bool
    issues: list[ComplianceIssue]


class ComplianceReviewRecord(BaseModel):
    report_id: str
    reviewer_id: str
    status: str
    comment: str


class ComplianceService:
    def __init__(self, audit: AuditService) -> None:
        self.audit = audit
        self._restricted_regex = re.compile("|".join(RESTRICTED_PATTERNS), re.IGNORECASE)

    def precheck(self, report: ReportArtifact) -> CompliancePrecheckResult:
        titles = {section.title for section in report.sections}
        issues: list[ComplianceIssue] = []

        if "风险提示" not in titles:
            issues.append(
                ComplianceIssue(
                    code="risk_section.missing",
                    severity="blocking",
                    message="缺少风险提示章节",
                )
            )

        if "投资建议" in titles and not any(
            section.citations for section in report.sections if section.title == "投资建议"
        ):
            issues.append(
                ComplianceIssue(
                    code="rating.citation_missing",
                    severity="warning",
                    message="投资建议缺少显式引用链路",
                )
            )

        found_words = self._scan_restricted_words(" ".join(section.body for section in report.sections))
        if found_words:
            issues.append(
                ComplianceIssue(
                    code="content.restricted_words",
                    severity="blocking",
                    message=f"报告正文包含受限词：{', '.join(found_words)}，请修改后重新提交审核",
                )
            )

        result = CompliancePrecheckResult(
            report_id=report.artifact_id,
            can_submit=not any(issue.severity == "blocking" for issue in issues),
            issues=issues,
        )
        self.audit.record_event(
            "compliance.prechecked",
            "system",
            "report_artifact",
            report.artifact_id,
            result.model_dump(mode="json"),
        )
        return result

    def review(
        self,
        report_id: str,
        reviewer_id: str,
        decision: str,
        comment: str,
    ) -> ComplianceReviewRecord:
        record = ComplianceReviewRecord(
            report_id=report_id,
            reviewer_id=reviewer_id,
            status=decision,
            comment=comment,
        )
        self.audit.record_event(
            "compliance.reviewed",
            reviewer_id,
            "report_artifact",
            report_id,
            record.model_dump(mode="json"),
        )
        return record

    def _scan_restricted_words(self, text: str) -> list[str]:
        found = self._restricted_regex.findall(text)
        return list(dict.fromkeys(found))
