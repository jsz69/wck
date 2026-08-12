from __future__ import annotations

import re

from pydantic import BaseModel

from app.core.errors import DomainError
from app.services.audit import AuditService

RESTRICTED_PATTERNS: list[str] = [
    r"稳赚",
    r"必涨",
    r"保证收益",
    r"承诺回报",
    r"无风险套利",
    r"保本",
    r"受限示例一",
    r"坐庄",
    r"拉抬",
    r"打压",
    r"受限示例二",
    r"老鼠仓",
    r"政策打压",
    r"国家打压",
    r"政治干预",
    r"体制问题",
    r"必然",
    r"一定",
    r"绝对",
]


class ModelResult(BaseModel):
    model_provider: str
    model_version: str
    text: str


class SensitiveWordError(DomainError):
    def __init__(self, found_words: list[str]) -> None:
        self.found_words = found_words
        super().__init__(
            code="prompt.restricted_words",
            message=f"Prompt 包含受限词：{', '.join(found_words)}，请修改后重试",
        )


class ModelGateway:
    def __init__(self, audit: AuditService, internal_model_available: bool = True) -> None:
        self.audit = audit
        self.internal_model_available = internal_model_available
        self._restricted_regex = re.compile("|".join(RESTRICTED_PATTERNS), re.IGNORECASE)

    def generate(self, task_type: str, data_level: str, prompt: str) -> ModelResult:
        found_words = self._check_restricted(prompt)
        if found_words:
            self.audit.record_event(
                "prompt.restricted_blocked",
                "system",
                "model_call",
                f"{task_type}:blocked",
                {"found_words": found_words, "prompt_preview": prompt[:200]},
            )
            raise SensitiveWordError(found_words)

        if data_level == "restricted":
            if not self.internal_model_available:
                raise DomainError("model.internal_required", "受限任务必须使用本地模型")
            result = ModelResult(
                model_provider="internal_llm",
                model_version="internal-research-v1",
                text="建议结论分级：增持。核心依据：盈利质量稳定、现金流良好、估值区间具备安全边际。",
            )
        else:
            result = ModelResult(
                model_provider="external_llm",
                model_version="external-public-v1",
                text="已完成公开资料整理。",
            )

        self.audit.record_event(
            "model.generated",
            "system",
            "model_call",
            f"{task_type}:{result.model_provider}",
            {
                "task_type": task_type,
                "data_level": data_level,
                "model_provider": result.model_provider,
            },
        )
        return result

    def _check_restricted(self, prompt: str) -> list[str]:
        found = self._restricted_regex.findall(prompt)
        return list(dict.fromkeys(found))
