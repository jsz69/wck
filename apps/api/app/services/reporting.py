from app.schemas.report import Citation, ReportArtifact, ReportSection
from app.services.audit import AuditService
from app.services.calculation import MetricsSnapshot, ValuationSnapshot
from app.services.data_source import DataSnapshot
from app.services.model_gateway import ModelResult


class ReportingService:
    def __init__(self, audit: AuditService) -> None:
        self.audit = audit

    def generate_report(
        self,
        data: DataSnapshot,
        metrics: MetricsSnapshot,
        valuation: ValuationSnapshot,
        investment_view: ModelResult,
        actor_id: str,
    ) -> ReportArtifact:
        artifact = ReportArtifact(
            artifact_id=f"report_{data.stock_code}_{valuation.snapshot_id}",
            report_type="company_deep_report",
            sections=[
                ReportSection(
                    title="公司概况",
                    body=f"{data.fields['company_name']}属于{data.fields['industry']}行业。",
                    citations=[
                        Citation(
                            source_type="data_snapshot",
                            source_snapshot_id=data.snapshot_id,
                            field_names=["company_name", "industry"],
                        )
                    ],
                ),
                ReportSection(
                    title="财务分析",
                    body=(
                        f"公司净利率为{metrics.metrics['net_margin']:.0%}，"
                        f"现金利润比为{metrics.metrics['cash_profit_ratio']}。"
                    ),
                    citations=[
                        Citation(
                            source_type="data_snapshot",
                            source_snapshot_id=data.snapshot_id,
                            field_names=["revenue", "net_profit", "operating_cash_flow"],
                        )
                    ],
                ),
                ReportSection(
                    title="估值分析",
                    body=f"目标价区间为{valuation.target_price_low}-{valuation.target_price_high}元。",
                    citations=[
                        Citation(
                            source_type="valuation_snapshot",
                            source_snapshot_id=valuation.snapshot_id,
                            field_names=["target_price_low", "target_price_high"],
                        )
                    ],
                ),
                ReportSection(title="投资建议", body=investment_view.text),
                ReportSection(title="风险提示", body="宏观需求波动、行业竞争加剧、估值假设不及预期。"),
            ],
            word_uri=f"artifacts/{data.stock_code}.docx",
            pdf_uri=f"artifacts/{data.stock_code}.pdf",
        )
        self.audit.record_event(
            "report.generated",
            actor_id,
            "report_artifact",
            artifact.artifact_id,
            artifact.model_dump(mode="json"),
        )
        return artifact
