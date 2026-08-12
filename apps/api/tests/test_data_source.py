from app.services.audit import AuditService
from app.services.data_source import DataSourceService


def test_collect_snapshot_includes_sources_and_manual_inputs():
    service = DataSourceService(audit=AuditService())

    snapshot = service.collect_snapshot(
        stock_code="600519",
        actor_id="analyst-001",
        manual_inputs={"channel_inventory": "稳定", "special_event": "无重大异常"},
    )

    assert snapshot.stock_code == "600519"
    assert snapshot.version.startswith("data_v")
    assert snapshot.sources == ["wind_mock", "eastmoney_mock", "manual_input"]
    assert snapshot.fields["revenue"] == 150_000_000_000
    assert snapshot.manual_inputs["channel_inventory"] == "稳定"
    assert snapshot.missing_fields == []
