from app.services.audit import AuditService
from app.services.calculation import CalculationService
from app.services.data_source import DataSourceService


def test_calculate_metrics_and_valuation_are_reproducible():
    audit = AuditService()
    data = DataSourceService(audit=audit).collect_snapshot("600519", "analyst-001")
    service = CalculationService(audit=audit)

    metrics = service.calculate_metrics(data)
    valuation = service.calculate_valuation(data, {"target_pe": 28.0, "shares": 1_256_000_000})

    assert metrics.formula_version == "formula_cn_a_v2026_08"
    assert metrics.metrics["net_margin"] == 0.52
    assert valuation.target_price_low == 1738.85
    assert valuation.target_price_high == 2125.26
    assert valuation.rating_suggestion == "增持"
