from app.services.audit import AuditService
from app.services.calculation import CalculationService
from app.services.data_source import DataSourceService
from app.services.model_gateway import ModelGateway
from app.services.reporting import ReportingService


def test_generate_report_json_contains_sections_and_citations():
    audit = AuditService()
    data = DataSourceService(audit).collect_snapshot("600519", "analyst-001")
    calculation = CalculationService(audit)
    metrics = calculation.calculate_metrics(data)
    valuation = calculation.calculate_valuation(data, {"target_pe": 28.0, "shares": 1_256_000_000})
    view = ModelGateway(audit).generate("investment_view", "restricted", "生成投资观点")

    report = ReportingService(audit).generate_report(data, metrics, valuation, view, "analyst-001")

    assert report.report_type == "company_deep_report"
    assert report.sections[0].title == "公司概况"
    assert report.sections[-1].title == "风险提示"
    assert report.sections[1].citations[0].source_snapshot_id == data.snapshot_id
    assert report.word_uri.endswith(".docx")
    assert report.pdf_uri.endswith(".pdf")
