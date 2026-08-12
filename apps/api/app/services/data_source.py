from __future__ import annotations

from uuid import uuid4

from pydantic import BaseModel, Field

from app.services.audit import AuditService


class DataSnapshot(BaseModel):
    snapshot_id: str
    stock_code: str
    version: str
    sources: list[str]
    fields: dict[str, float | str]
    manual_inputs: dict[str, str] = Field(default_factory=dict)
    missing_fields: list[str] = Field(default_factory=list)
    abnormal_fields: list[str] = Field(default_factory=list)


class DataSourceService:
    def __init__(self, audit: AuditService) -> None:
        self.audit = audit
        self._version_counter = 0

    def collect_snapshot(
        self,
        stock_code: str,
        actor_id: str,
        manual_inputs: dict[str, str] | None = None,
    ) -> DataSnapshot:
        self._version_counter += 1
        manual_inputs = manual_inputs or {}
        sources = ["wind_mock", "eastmoney_mock"]
        if manual_inputs:
            sources.append("manual_input")

        snapshot = DataSnapshot(
            snapshot_id=f"data_{stock_code}_{uuid4().hex}",
            stock_code=stock_code,
            version=f"data_v{self._version_counter}",
            sources=sources,
            fields={
                "company_name": "贵州茅台",
                "industry": "食品饮料",
                "revenue": 150_000_000_000,
                "net_profit": 78_000_000_000,
                "operating_cash_flow": 82_000_000_000,
                "market_cap": 2_100_000_000_000,
            },
            manual_inputs=manual_inputs,
        )
        self.audit.record_event(
            "data.snapshot_created",
            actor_id,
            "data_snapshot",
            snapshot.snapshot_id,
            snapshot.model_dump(mode="json"),
        )
        return snapshot
