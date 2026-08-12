import pytest

from app.core.errors import DomainError
from app.services.audit import AuditService
from app.services.model_gateway import ModelGateway, SensitiveWordError


def test_restricted_investment_view_uses_internal_model():
    gateway = ModelGateway(audit=AuditService())

    result = gateway.generate(
        task_type="investment_view",
        data_level="restricted",
        prompt="基于已确认估值快照生成投资建议",
    )

    assert result.model_provider == "internal_llm"
    assert "增持" in result.text


def test_restricted_task_never_uses_external_model():
    gateway = ModelGateway(audit=AuditService(), internal_model_available=False)

    with pytest.raises(DomainError) as error:
        gateway.generate("investment_view", "restricted", "生成结论分级建议")

    assert error.value.code == "model.internal_required"


def test_restricted_prompt_raises_blocking_error():
    gateway = ModelGateway(audit=AuditService())

    with pytest.raises(SensitiveWordError) as error:
        gateway.generate(
            task_type="investment_view",
            data_level="restricted",
            prompt="这只股票明年必涨，估值稳赚不赔",
        )

    assert "必涨" in error.value.found_words
    assert "稳赚" in error.value.found_words
    assert error.value.code == "prompt.restricted_words"


def test_restricted_prompt_with_multiple_words_returns_all():
    gateway = ModelGateway(audit=AuditService())

    with pytest.raises(SensitiveWordError) as error:
        gateway.generate(
            task_type="investment_view",
            data_level="restricted",
            prompt="示例文本包含受限示例一、绝对和政策打压",
        )

    assert "受限示例一" in error.value.found_words
    assert "绝对" in error.value.found_words
    assert "政策打压" in error.value.found_words
