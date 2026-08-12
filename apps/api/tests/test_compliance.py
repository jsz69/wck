from app.schemas.report import ReportArtifact, ReportSection
from app.services.audit import AuditService
from app.services.compliance import ComplianceService


def test_precheck_blocks_missing_risk_section():
    report = ReportArtifact(
        artifact_id="report_001",
        report_type="company_deep_report",
        sections=[ReportSection(title="投资建议", body="建议买入，目标价 100 元。")],
        word_uri="artifacts/report.docx",
        pdf_uri="artifacts/report.pdf",
    )

    result = ComplianceService(AuditService()).precheck(report)

    assert result.can_submit is False
    assert result.issues[0].severity == "blocking"
    assert result.issues[0].code == "risk_section.missing"


def test_review_records_rejection_comment():
    service = ComplianceService(AuditService())

    review = service.review("report_001", "reviewer-001", "rejected", "结论分级依据不足")

    assert review.status == "rejected"
    assert review.comment == "结论分级依据不足"


def test_precheck_blocks_restricted_words_in_report():
    report = ReportArtifact(
        artifact_id="report_001",
        report_type="company_deep_report",
        sections=[
            ReportSection(title="公司概况", body="公司主营业务稳定。"),
            ReportSection(title="投资建议", body="这只股票明年必涨，目标价 200 元，绝对值得买入。"),
            ReportSection(title="风险提示", body="市场风险、政策风险存在。"),
        ],
        word_uri="artifacts/report.docx",
        pdf_uri="artifacts/report.pdf",
    )

    result = ComplianceService(AuditService()).precheck(report)

    assert result.can_submit is False
    assert any(issue.code == "content.restricted_words" for issue in result.issues)
    restricted_issue = next(i for i in result.issues if i.code == "content.restricted_words")
    assert "必涨" in restricted_issue.message
    assert "绝对" in restricted_issue.message


def test_precheck_passes_without_restricted_words():
    report = ReportArtifact(
        artifact_id="report_002",
        report_type="company_deep_report",
        sections=[
            ReportSection(title="公司概况", body="公司主营业务稳定。"),
            ReportSection(title="投资建议", body="建议增持，目标价 200 元。具备增长潜力。"),
            ReportSection(title="风险提示", body="市场风险、政策风险存在。"),
        ],
        word_uri="artifacts/report.docx",
        pdf_uri="artifacts/report.pdf",
    )

    result = ComplianceService(AuditService()).precheck(report)

    assert not any(issue.code == "content.restricted_words" for issue in result.issues)
