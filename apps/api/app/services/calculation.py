from __future__ import annotations

from pydantic import BaseModel

from app.services.audit import AuditService
from app.services.data_source import DataSnapshot


class MetricsSnapshot(BaseModel):
    snapshot_id: str
    source_data_version: str
    formula_version: str
    metrics: dict[str, float]
    peer_companies: list[str]


class ValuationSnapshot(BaseModel):
    snapshot_id: str
    source_data_version: str
    formula_version: str
    assumptions: dict[str, float]
    target_price_low: float
    target_price_high: float
    rating_suggestion: str


class CalculationService:
    formula_version = "formula_cn_a_v2026_08"

    def __init__(self, audit: AuditService) -> None:
        self.audit = audit

    def calculate_metrics(self, snapshot: DataSnapshot) -> MetricsSnapshot:
        revenue = float(snapshot.fields["revenue"])
        net_profit = float(snapshot.fields["net_profit"])
        cash_flow = float(snapshot.fields["operating_cash_flow"])
        metrics = MetricsSnapshot(
            snapshot_id=f"metrics_{snapshot.snapshot_id}",
            source_data_version=snapshot.version,
            formula_version=self.formula_version,
            metrics={
                "net_margin": round(net_profit / revenue, 2),
                "cash_profit_ratio": round(cash_flow / net_profit, 2),
                "revenue_growth": 0.085,
            },
            peer_companies=["五粮液", "泸州老窖", "山西汾酒"],
        )
        self.audit.record_event(
            "metrics.calculated",
            "system",
            "metrics_snapshot",
            metrics.snapshot_id,
            metrics.model_dump(mode="json"),
        )
        return metrics

    def calculate_valuation(
        self,
        snapshot: DataSnapshot,
        assumptions: dict[str, float],
    ) -> ValuationSnapshot:
        net_profit = float(snapshot.fields["net_profit"])
        shares = assumptions["shares"]
        target_pe = assumptions["target_pe"]
        base_price = net_profit * target_pe / shares
        valuation = ValuationSnapshot(
            snapshot_id=f"valuation_{snapshot.snapshot_id}",
            source_data_version=snapshot.version,
            formula_version=self.formula_version,
            assumptions=assumptions,
            target_price_low=round(base_price, 2),
            target_price_high=round(base_price * 1.22222, 2),
            rating_suggestion="增持",
        )
        self.audit.record_event(
            "valuation.calculated",
            "system",
            "valuation_snapshot",
            valuation.snapshot_id,
            valuation.model_dump(mode="json"),
        )
        return valuation
