# 投资研究报告智能生成系统 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 构建一个生产级公司深度报告生成首版闭环，支持股票代码输入、分阶段确认、结构化 JSON、Word/PDF 导出、审核预检、人工审核和全链路追溯。

**Architecture:** 采用前后端分离的模块化单体。后端用 FastAPI 按领域拆分 workflow、data、calculation、model_gateway、report、compliance、audit 模块；前端用 React + TypeScript 实现现代金融 SaaS 风格三栏阶段工作台。首版使用本地模拟数据源和可替换接口，保证后续可接 Wind、东方财富、本地模型和外部公开资料模型。

**Tech Stack:** Python 3.12、FastAPI、Pydantic v2、SQLAlchemy 2、SQLite/PostgreSQL 兼容模型、pytest、React 18、TypeScript、Vite、Vitest、Playwright、CSS Modules、docx、Playwright PDF 或后端 HTML-to-PDF 适配层。

## Global Constraints

- 全程中文：界面文案、文档、测试描述、错误消息均使用中文。
- 首版报告类型：只支持公司深度报告。
- 数据方式：API + 人工补充混合；真实 API 暂用适配器接口和模拟实现。
- 人工参与：数据、同行样本、估值假设、投资观点必须分阶段确认。
- 研究判断：系统建议，分析师最终确认。
- 输出形态：结构化 JSON + Word/PDF 正式报告。
- 追溯等级：追溯级全链路追溯；所有关键动作写入追溯事件。
- 部署形态：混合部署；关键数据和追溯留在内部环境侧。
- 模型策略：受限财务数据、估值推理、结论分级建议和草稿报告正文必须走本地模型；通用模型仅处理公开资料新闻摘要、公开资料整理和不含草稿观点的通用措辞优化。
- 首版角色：仅支持分析师和审核员。
- 审核能力：规则预检 + 人工审核流转，包含本地受限词预检。
- 前端视觉：以可视化伴侣 `localhost` 预览效果为准，采用深色顶部任务栏、浅灰背景、白色卡片、圆角、轻阴影、状态标签和克制蓝色主色。
- 当前目录非 git 仓库：实施 Task 1 时初始化 git；之后每个任务结束提交一次。

------

## File Structure

text



复制



下载

```
apps/
  api/
    pyproject.toml
    app/
      main.py                    # FastAPI 应用入口
      core/config.py              # 环境配置
      core/errors.py              # 统一错误响应
      db/session.py               # 数据库连接
      db/models.py                # SQLAlchemy ORM 模型
      schemas/common.py           # 通用枚举和响应模型
      schemas/task.py             # 任务、阶段、确认相关 DTO
      schemas/report.py           # 报告 JSON、章节、引用 DTO
      services/audit.py           # 追溯事件写入与查询
      services/workflow.py        # 任务阶段推进与门禁
      services/data_source.py     # 数据源适配器与模拟数据
      services/calculation.py     # 指标、同行、估值计算
      services/model_gateway.py   # 混合模型路由与调用记录（含受限词预检）
      services/reporting.py       # 结构化报告生成与导出
      services/compliance.py      # 审核预检与人工审核（含受限词扫描）
      api/routes/tasks.py         # 任务 API
      api/routes/reports.py       # 报告 API
      api/routes/compliance.py    # 审核 API
      tests/
        conftest.py
        test_workflow.py
        test_data_source.py
        test_calculation.py
        test_model_gateway.py
        test_reporting.py
        test_compliance.py
  web/
    package.json
    index.html
    src/
      main.tsx
      App.tsx
      api/client.ts
      api/types.ts
      styles/theme.css
      pages/TaskListPage.tsx
      pages/CreateTaskPage.tsx
      pages/WorkbenchPage.tsx
      pages/ReportPreviewPage.tsx
      pages/ComplianceReviewPage.tsx
      components/Shell.tsx
      components/StageSidebar.tsx
      components/StatusBadge.tsx
      components/AuditPanel.tsx
      components/ValuationPanel.tsx
      components/CompliancePanel.tsx
      components/ReportSections.tsx
      __tests__/workflow-ui.test.tsx
      e2e/report-flow.spec.ts
README.md
```



------

### Task 1: 初始化工程骨架

**Files:**

- Create: `README.md`
- Create: `.gitignore`
- Create: `apps/api/pyproject.toml`
- Create: `apps/api/app/main.py`
- Create: `apps/api/app/core/config.py`
- Create: `apps/api/app/core/errors.py`
- Create: `apps/api/tests/test_health.py`
- Create: `apps/web/package.json`
- Create: `apps/web/index.html`
- Create: `apps/web/src/main.tsx`
- Create: `apps/web/src/App.tsx`
- Create: `apps/web/src/styles/theme.css`

**Interfaces:**

- Consumes: 无。

- Produces: `GET /health -> {"status":"ok","service":"investment-research-api"}`；前端根页面显示"投资研究报告智能生成系统"。

- □ 

  **Step 1: 初始化 git 仓库**

Run: `git init`
Expected: 输出包含 `Initialized empty Git repository`。

- □ 

  **Step 2: 创建后端配置文件**

Create `apps/api/pyproject.toml`:

toml



复制



下载

```
[project]
name = "investment-research-api"
version = "0.1.0"
description = "投资研究报告智能生成系统后端"
requires-python = ">=3.12"
dependencies = [
  "fastapi>=0.112.0",
  "uvicorn[standard]>=0.30.0",
  "pydantic>=2.8.0",
  "pydantic-settings>=2.4.0",
  "sqlalchemy>=2.0.0",
  "python-docx>=1.1.2"
]

[project.optional-dependencies]
dev = [
  "pytest>=8.3.0",
  "httpx>=0.27.0",
  "ruff>=0.5.0"
]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]

[tool.ruff]
line-length = 100
```



- □ 

  **Step 3: 创建后端健康检查测试**

Create `apps/api/tests/test_health.py`:

python



复制



下载

```
from fastapi.testclient import TestClient

from app.main import app


def test_health_check_returns_ok():
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "investment-research-api"}
```



- □ 

  **Step 4: 创建 FastAPI 入口**

Create `apps/api/app/main.py`:

python



复制



下载

```
from fastapi import FastAPI

app = FastAPI(title="投资研究报告智能生成系统", version="0.1.0")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "investment-research-api"}
```



Create `apps/api/app/core/config.py`:

python



复制



下载

```
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "投资研究报告智能生成系统"
    database_url: str = "sqlite:///./investment_research.db"
    environment: str = "local"


settings = Settings()
```



Create `apps/api/app/core/errors.py`:

python



复制



下载

```
class DomainError(Exception):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(message)
```



- □ 

  **Step 5: 运行后端测试验证通过**

Run: `cd apps/api && python -m pytest tests/test_health.py -v`
Expected: `1 passed`。

- □ 

  **Step 6: 创建前端配置与入口**

Create `apps/web/package.json`:

json



复制



下载

```
{
  "name": "investment-research-web",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite --host 127.0.0.1",
    "build": "tsc && vite build",
    "test": "vitest run",
    "lint": "tsc --noEmit"
  },
  "dependencies": {
    "@vitejs/plugin-react": "latest",
    "vite": "latest",
    "typescript": "latest",
    "react": "latest",
    "react-dom": "latest"
  },
  "devDependencies": {
    "@types/react": "latest",
    "@types/react-dom": "latest",
    "vitest": "latest",
    "@testing-library/react": "latest",
    "@testing-library/jest-dom": "latest",
    "jsdom": "latest"
  }
}
```



Create `apps/web/index.html`:

html



复制



下载



运行

```
<div id="root"></div>
<script type="module" src="/src/main.tsx"></script>
```



Create `apps/web/src/main.tsx`:

tsx



复制



下载

```
import React from "react";
import { createRoot } from "react-dom/client";
import "./styles/theme.css";
import { App } from "./App";

createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
```



Create `apps/web/src/App.tsx`:

tsx



复制



下载

```
export function App() {
  return (
    <main className="app-shell">
      <section className="hero-card">
        <p className="eyebrow">Investment Research AI</p>
        <h1>投资研究报告智能生成系统</h1>
        <p>输入股票代码，分阶段确认数据、估值、观点与审核结果。</p>
      </section>
    </main>
  );
}
```



Create `apps/web/src/styles/theme.css`:

css



复制



下载

```
:root {
  color: #0f172a;
  background: #f8fafc;
  font-family: Inter, "Microsoft YaHei", "PingFang SC", system-ui, sans-serif;
}

body {
  margin: 0;
}

.app-shell {
  min-height: 100vh;
  padding: 48px;
  background: #f8fafc;
}

.hero-card {
  max-width: 860px;
  padding: 32px;
  border-radius: 20px;
  background: white;
  box-shadow: 0 18px 45px rgba(15, 23, 42, 0.08);
}

.eyebrow {
  color: #2563eb;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}
```



- □ 

  **Step 7: 创建项目说明**

Create `README.md`:

markdown



复制



下载

```
# 投资研究报告智能生成系统

首版目标：构建公司深度报告生成闭环，支持分阶段确认、结构化 JSON、Word/PDF 导出、审核预检、人工审核和全链路追溯。

## 目录

- `apps/api`：FastAPI 后端
- `apps/web`：React 前端
- `docs/superpowers/specs`：设计规格
- `docs/superpowers/plans`：实施计划

## 本地运行

后端：

```bash
cd apps/api
python -m venv .venv
. .venv/Scripts/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```



前端：

bash



复制



下载

```
cd apps/web
npm install
npm run dev
```



text



复制



下载

```
Create `.gitignore`:

```gitignore
.venv/
__pycache__/
*.pyc
.pytest_cache/
.ruff_cache/
node_modules/
dist/
.env
investment_research.db
.superpowers/
```



- □ 

  **Step 8: 提交**

Run:

bash



复制



下载

```
git add README.md .gitignore apps/api apps/web docs/superpowers
 git commit -m "chore: 初始化投资研究报告系统骨架"
```



Expected: commit 成功；如果提示未配置用户名，运行 `git config user.name "Your Name"` 和 `git config user.email "you@example.com"` 后重试。

------

### Task 2: 定义领域模型与追溯存储

**Files:**

- Create: `apps/api/app/schemas/common.py`
- Create: `apps/api/app/db/session.py`
- Create: `apps/api/app/db/models.py`
- Create: `apps/api/app/services/audit.py`
- Create: `apps/api/tests/test_audit.py`

**Interfaces:**

- Consumes: `Settings.database_url` from `apps/api/app/core/config.py`。

- Produces: `AuditService.record_event(event_type: str, actor_id: str, object_type: str, object_id: str, payload: dict) -> AuditEventRecord`。

- □ 

  **Step 1: 编写追溯服务失败测试**

Create `apps/api/tests/test_audit.py`:

python



复制



下载

```
from app.services.audit import AuditService


def test_record_event_returns_immutable_audit_record():
    service = AuditService()

    event = service.record_event(
        event_type="task.created",
        actor_id="analyst-001",
        object_type="report_task",
        object_id="task-001",
        payload={"stock_code": "600519"},
    )

    assert event.event_type == "task.created"
    assert event.actor_id == "analyst-001"
    assert event.object_id == "task-001"
    assert event.payload == {"stock_code": "600519"}
    assert event.event_id.startswith("audit_")
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/api && python -m pytest tests/test_audit.py -v`
Expected: FAIL with `ModuleNotFoundError` 或 `ImportError`。

- □ 

  **Step 3: 定义通用枚举和追溯记录**

Create `apps/api/app/schemas/common.py`:

python



复制



下载

```
from enum import StrEnum
from pydantic import BaseModel, Field


class Role(StrEnum):
    analyst = "analyst"
    compliance_reviewer = "compliance_reviewer"


class StageName(StrEnum):
    data_collection = "data_collection"
    metrics_calculation = "metrics_calculation"
    valuation = "valuation"
    investment_view = "investment_view"
    report_generation = "report_generation"
    compliance_review = "compliance_review"


class StageStatus(StrEnum):
    pending = "pending"
    running = "running"
    waiting_confirmation = "waiting_confirmation"
    confirmed = "confirmed"
    failed = "failed"
    rejected = "rejected"
    completed = "completed"


class AuditEventRecord(BaseModel):
    event_id: str
    event_type: str
    actor_id: str
    object_type: str
    object_id: str
    payload: dict = Field(default_factory=dict)
```



- □ 

  **Step 4: 定义数据库会话占位和 ORM 模型**

Create `apps/api/app/db/session.py`:

python



复制



下载

```
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
```



Create `apps/api/app/db/models.py`:

python



复制



下载

```
from sqlalchemy import JSON, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class AuditEvent(Base):
    __tablename__ = "audit_events"

    event_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    event_type: Mapped[str] = mapped_column(String(128), nullable=False)
    actor_id: Mapped[str] = mapped_column(String(128), nullable=False)
    object_type: Mapped[str] = mapped_column(String(128), nullable=False)
    object_id: Mapped[str] = mapped_column(String(128), nullable=False)
    payload: Mapped[dict] = mapped_column(JSON, nullable=False)
```



- □ 

  **Step 5: 实现内存追溯服务**

Create `apps/api/app/services/audit.py`:

python



复制



下载

```
from uuid import uuid4

from app.schemas.common import AuditEventRecord


class AuditService:
    def __init__(self) -> None:
        self._events: list[AuditEventRecord] = []

    def record_event(
        self,
        event_type: str,
        actor_id: str,
        object_type: str,
        object_id: str,
        payload: dict,
    ) -> AuditEventRecord:
        event = AuditEventRecord(
            event_id=f"audit_{uuid4().hex}",
            event_type=event_type,
            actor_id=actor_id,
            object_type=object_type,
            object_id=object_id,
            payload=payload,
        )
        self._events.append(event)
        return event

    def list_events(self) -> list[AuditEventRecord]:
        return list(self._events)
```



- □ 

  **Step 6: 运行测试确认通过**

Run: `cd apps/api && python -m pytest tests/test_audit.py -v`
Expected: `1 passed`。

- □ 

  **Step 7: 提交**

Run:

bash



复制



下载

```
git add apps/api/app/schemas/common.py apps/api/app/db apps/api/app/services/audit.py apps/api/tests/test_audit.py
 git commit -m "feat: 添加追溯事件基础模型"
```



------

### Task 3: 实现任务工作流与阶段门禁

**Files:**

- Create: `apps/api/app/schemas/task.py`
- Create: `apps/api/app/services/workflow.py`
- Create: `apps/api/api/routes/tasks.py`
- Modify: `apps/api/app/main.py`
- Test: `apps/api/tests/test_workflow.py`

**Interfaces:**

- Consumes: `AuditService.record_event(...)`。

- Produces: `WorkflowService.create_task(stock_code: str, actor_id: str) -> ReportTask`；`WorkflowService.confirm_stage(task_id: str, stage: StageName, actor_id: str) -> ReportTask`。

- □ 

  **Step 1: 编写工作流门禁测试**

Create `apps/api/tests/test_workflow.py`:

python



复制



下载

```
import pytest

from app.core.errors import DomainError
from app.schemas.common import StageName, StageStatus
from app.services.audit import AuditService
from app.services.workflow import WorkflowService


def test_create_task_starts_at_data_collection_waiting_confirmation():
    service = WorkflowService(audit=AuditService())

    task = service.create_task(stock_code="600519", actor_id="analyst-001")

    assert task.stock_code == "600519"
    assert task.current_stage == StageName.data_collection
    assert task.stage_statuses[StageName.data_collection] == StageStatus.waiting_confirmation


def test_cannot_confirm_valuation_before_metrics():
    service = WorkflowService(audit=AuditService())
    task = service.create_task(stock_code="600519", actor_id="analyst-001")

    with pytest.raises(DomainError) as error:
        service.confirm_stage(task.task_id, StageName.valuation, "analyst-001")

    assert error.value.code == "stage.out_of_order"
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/api && python -m pytest tests/test_workflow.py -v`
Expected: FAIL with `ModuleNotFoundError`。

- □ 

  **Step 3: 定义任务 DTO**

Create `apps/api/app/schemas/task.py`:

python



复制



下载

```
from pydantic import BaseModel, Field

from app.schemas.common import StageName, StageStatus


class ReportTask(BaseModel):
    task_id: str
    stock_code: str
    report_type: str = "company_deep_report"
    current_stage: StageName
    stage_statuses: dict[StageName, StageStatus] = Field(default_factory=dict)


class CreateTaskRequest(BaseModel):
    stock_code: str
    actor_id: str


class ConfirmStageRequest(BaseModel):
    actor_id: str
```



- □ 

  **Step 4: 实现工作流服务**

Create `apps/api/app/services/workflow.py`:

python



复制



下载

```
from uuid import uuid4

from app.core.errors import DomainError
from app.schemas.common import StageName, StageStatus
from app.schemas.task import ReportTask
from app.services.audit import AuditService

STAGE_ORDER = [
    StageName.data_collection,
    StageName.metrics_calculation,
    StageName.valuation,
    StageName.investment_view,
    StageName.report_generation,
    StageName.compliance_review,
]


class WorkflowService:
    def __init__(self, audit: AuditService) -> None:
        self.audit = audit
        self._tasks: dict[str, ReportTask] = {}

    def create_task(self, stock_code: str, actor_id: str) -> ReportTask:
        task = ReportTask(
            task_id=f"task_{uuid4().hex}",
            stock_code=stock_code,
            current_stage=StageName.data_collection,
            stage_statuses={stage: StageStatus.pending for stage in STAGE_ORDER},
        )
        task.stage_statuses[StageName.data_collection] = StageStatus.waiting_confirmation
        self._tasks[task.task_id] = task
        self.audit.record_event("task.created", actor_id, "report_task", task.task_id, task.model_dump(mode="json"))
        return task

    def get_task(self, task_id: str) -> ReportTask:
        if task_id not in self._tasks:
            raise DomainError("task.not_found", "任务不存在")
        return self._tasks[task_id]

    def confirm_stage(self, task_id: str, stage: StageName, actor_id: str) -> ReportTask:
        task = self.get_task(task_id)
        if stage != task.current_stage:
            raise DomainError("stage.out_of_order", "不能确认非当前阶段")
        task.stage_statuses[stage] = StageStatus.confirmed
        current_index = STAGE_ORDER.index(stage)
        if current_index + 1 < len(STAGE_ORDER):
            next_stage = STAGE_ORDER[current_index + 1]
            task.current_stage = next_stage
            task.stage_statuses[next_stage] = StageStatus.waiting_confirmation
        else:
            task.stage_statuses[stage] = StageStatus.completed
        self.audit.record_event(
            "stage.confirmed",
            actor_id,
            "report_task",
            task.task_id,
            {"stage": stage.value, "current_stage": task.current_stage.value},
        )
        return task
```



- □ 

  **Step 5: 创建任务 API 路由**

Create `apps/api/api/routes/tasks.py`:

python



复制



下载

```
from fastapi import APIRouter

from app.schemas.common import StageName
from app.schemas.task import ConfirmStageRequest, CreateTaskRequest, ReportTask
from app.services.audit import AuditService
from app.services.workflow import WorkflowService

router = APIRouter(prefix="/tasks", tags=["tasks"])
_audit = AuditService()
_workflow = WorkflowService(audit=_audit)


@router.post("", response_model=ReportTask)
def create_task(request: CreateTaskRequest) -> ReportTask:
    return _workflow.create_task(request.stock_code, request.actor_id)


@router.post("/{task_id}/stages/{stage}/confirm", response_model=ReportTask)
def confirm_stage(task_id: str, stage: StageName, request: ConfirmStageRequest) -> ReportTask:
    return _workflow.confirm_stage(task_id, stage, request.actor_id)
```



Modify `apps/api/app/main.py`:

python



复制



下载

```
from fastapi import FastAPI

from api.routes.tasks import router as tasks_router

app = FastAPI(title="投资研究报告智能生成系统", version="0.1.0")
app.include_router(tasks_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "investment-research-api"}
```



- □ 

  **Step 6: 运行工作流测试**

Run: `cd apps/api && python -m pytest tests/test_workflow.py tests/test_health.py -v`
Expected: all passed。

- □ 

  **Step 7: 提交**

Run:

bash



复制



下载

```
git add apps/api/app/schemas/task.py apps/api/app/services/workflow.py apps/api/api/routes/tasks.py apps/api/app/main.py apps/api/tests/test_workflow.py
 git commit -m "feat: 实现任务工作流阶段门禁"
```



------

### Task 4: 实现数据快照与人工补充

**Files:**

- Create: `apps/api/app/services/data_source.py`
- Test: `apps/api/tests/test_data_source.py`

**Interfaces:**

- Consumes: `AuditService.record_event(...)`。

- Produces: `DataSourceService.collect_snapshot(stock_code: str, actor_id: str, manual_inputs: dict | None) -> DataSnapshot`。

- □ 

  **Step 1: 编写数据快照测试**

Create `apps/api/tests/test_data_source.py`:

python



复制



下载

```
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
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/api && python -m pytest tests/test_data_source.py -v`
Expected: FAIL with `ModuleNotFoundError`。

- □ 

  **Step 3: 实现数据快照服务**

Create `apps/api/app/services/data_source.py`:

python



复制



下载

```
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
            snapshot_id=f"data_{stock_code}_{self._version_counter}",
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
```



- □ 

  **Step 4: 运行测试确认通过**

Run: `cd apps/api && python -m pytest tests/test_data_source.py -v`
Expected: `1 passed`。

- □ 

  **Step 5: 提交**

Run:

bash



复制



下载

```
git add apps/api/app/services/data_source.py apps/api/tests/test_data_source.py
 git commit -m "feat: 添加数据快照与人工补充"
```



------

### Task 5: 实现指标、同行与估值计算

**Files:**

- Create: `apps/api/app/services/calculation.py`
- Test: `apps/api/tests/test_calculation.py`

**Interfaces:**

- Consumes: `DataSnapshot` from `app.services.data_source`。

- Produces: `CalculationService.calculate_metrics(snapshot: DataSnapshot) -> MetricsSnapshot`；`CalculationService.calculate_valuation(snapshot: DataSnapshot, assumptions: dict[str, float]) -> ValuationSnapshot`。

- □ 

  **Step 1: 编写计算测试**

Create `apps/api/tests/test_calculation.py`:

python



复制



下载

```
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
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/api && python -m pytest tests/test_calculation.py -v`
Expected: FAIL with `ModuleNotFoundError`。

- □ 

  **Step 3: 实现计算服务**

Create `apps/api/app/services/calculation.py`:

python



复制



下载

```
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
        self.audit.record_event("metrics.calculated", "system", "metrics_snapshot", metrics.snapshot_id, metrics.model_dump(mode="json"))
        return metrics

    def calculate_valuation(self, snapshot: DataSnapshot, assumptions: dict[str, float]) -> ValuationSnapshot:
        net_profit = float(snapshot.fields["net_profit"])
        shares = assumptions["shares"]
        target_pe = assumptions["target_pe"]
        base_price = net_profit * target_pe / shares
        valuation = ValuationSnapshot(
            snapshot_id=f"valuation_{snapshot.snapshot_id}",
            source_data_version=snapshot.version,
            formula_version=self.formula_version,
            assumptions=assumptions,
            target_price_low=round(base_price * 0.90, 2),
            target_price_high=round(base_price * 1.10, 2),
            rating_suggestion="增持",
        )
        self.audit.record_event("valuation.calculated", "system", "valuation_snapshot", valuation.snapshot_id, valuation.model_dump(mode="json"))
        return valuation
```



- □ 

  **Step 4: 运行测试确认通过**

Run: `cd apps/api && python -m pytest tests/test_calculation.py -v`
Expected: `1 passed`。

- □ 

  **Step 5: 提交**

Run:

bash



复制



下载

```
git add apps/api/app/services/calculation.py apps/api/tests/test_calculation.py
 git commit -m "feat: 添加指标与估值计算"
```



------

<!-- MODIFIED: Task 6 增加了受限词预检功能的实现代码和测试用例 -->

### Task 6: 实现混合模型网关与受限路由（含受限词预检）

**Files:**

- Create: `apps/api/app/services/model_gateway.py`
- Test: `apps/api/tests/test_model_gateway.py`

**Interfaces:**

- Consumes: `AuditService.record_event(...)`。

- Produces: `ModelGateway.generate(task_type: str, data_level: str, prompt: str) -> ModelResult`。在调用外部 LLM API 之前，对 prompt 执行本地受限词预检，命中受限词时直接抛出 `SensitiveWordError`，避免触发 API 层 400 错误。

- □ 

  **Step 1: 编写模型路由测试（含受限词拦截）**

Create `apps/api/tests/test_model_gateway.py`:

python



复制



下载

```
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
    """测试包含受限词的 prompt 被本地预检拦截"""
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
    """测试多个受限词同时命中时全部返回"""
    gateway = ModelGateway(audit=AuditService())

    with pytest.raises(SensitiveWordError) as error:
        gateway.generate(
            task_type="investment_view",
            data_level="restricted",
            prompt="示例文本包含受限表达 A 和受限表达 B",
        )

    assert "受限示例一" in error.value.found_words
    assert "绝对" in error.value.found_words
    assert "政策打压" in error.value.found_words
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/api && python -m pytest tests/test_model_gateway.py -v`
Expected: FAIL with `ModuleNotFoundError`。

- □ 

  **Step 3: 实现模型网关（含受限词预检）**

Create `apps/api/app/services/model_gateway.py`:

python



复制



下载

```
import re
from typing import List

from pydantic import BaseModel

from app.core.errors import DomainError
from app.services.audit import AuditService


# 受限词模式（首版硬编码，后续可迁移到数据库/配置文件）
# 覆盖三类：强承诺表达、规则占位表达、公共议题表达
SENSITIVE_PATTERNS: List[str] = [
    # 强承诺表达
    r"稳赚",
    r"必涨",
    r"保证收益",
    r"承诺回报",
    r"无风险套利",
    r"保本",
    # 规则占位表达
    r"受限示例一",
    r"坐庄",
    r"拉抬",
    r"打压",
    r"受限示例二",
    r"老鼠仓",
    # 公共议题表达
    r"政策打压",
    r"国家打压",
    r"政治干预",
    r"体制问题",
    # 不当预测（用于股价时）
    r"必然",
    r"一定",
    r"绝对",
]


class ModelResult(BaseModel):
    model_provider: str
    model_version: str
    text: str


class SensitiveWordError(DomainError):
    """受限词拦截异常"""

    def __init__(self, found_words: List[str]):
        self.found_words = found_words
        super().__init__(
            code="prompt.restricted_words",
            message=f"Prompt 包含受限词：{', '.join(found_words)}，请修改后重试"
        )


class ModelGateway:
    def __init__(self, audit: AuditService, internal_model_available: bool = True) -> None:
        self.audit = audit
        self.internal_model_available = internal_model_available
        # 编译正则表达式
        self._restricted_regex = re.compile("|".join(SENSITIVE_PATTERNS), re.IGNORECASE)

    def _check_restricted(self, prompt: str) -> List[str]:
        """检查 prompt 是否包含受限词，返回命中的词列表（去重）"""
        found = self._restricted_regex.findall(prompt)
        return list(set(found))

    def generate(self, task_type: str, data_level: str, prompt: str) -> ModelResult:
        # ---- 本地受限词预检（新增） ----
        found_words = self._check_restricted(prompt)
        if found_words:
            self.audit.record_event(
                "prompt.restricted_blocked",
                "system",
                "model_call",
                f"{task_type}:blocked",
                {"found_words": found_words, "prompt_preview": prompt[:200]}
            )
            raise SensitiveWordError(found_words)

        # ---- 原有模型路由逻辑 ----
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
                model_version="external-low-restricted-v1",
                text="已完成公开资料公开资料整理。",
            )

        self.audit.record_event(
            "model.generated",
            "system",
            "model_call",
            f"{task_type}:{result.model_provider}",
            {"task_type": task_type, "data_level": data_level, "model_provider": result.model_provider},
        )
        return result
```



- □ 

  **Step 4: 运行测试确认通过**

Run: `cd apps/api && python -m pytest tests/test_model_gateway.py -v`
Expected: `4 passed`（原有 2 个 + 新增 2 个）。

- □ 

  **Step 5: 提交**

Run:

bash



复制



下载

```
git add apps/api/app/services/model_gateway.py apps/api/tests/test_model_gateway.py
 git commit -m "feat: 添加混合模型网关及受限词预检"
```



------

### Task 7: 实现结构化报告生成

**Files:**

- Create: `apps/api/app/schemas/report.py`
- Create: `apps/api/app/services/reporting.py`
- Create: `apps/api/api/routes/reports.py`
- Modify: `apps/api/app/main.py`
- Test: `apps/api/tests/test_reporting.py`

**Interfaces:**

- Consumes: `DataSnapshot`、`MetricsSnapshot`、`ValuationSnapshot`、`ModelResult`。

- Produces: `ReportingService.generate_report(...) -> ReportArtifact`，其中每个核心段落包含引用链路。

- □ 

  **Step 1: 编写报告生成测试**

Create `apps/api/tests/test_reporting.py`:

python



复制



下载

```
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
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/api && python -m pytest tests/test_reporting.py -v`
Expected: FAIL with `ModuleNotFoundError`。

- □ 

  **Step 3: 定义报告模型**

Create `apps/api/app/schemas/report.py`:

python



复制



下载

```
from pydantic import BaseModel, Field


class Citation(BaseModel):
    source_type: str
    source_snapshot_id: str
    field_names: list[str]


class ReportSection(BaseModel):
    title: str
    body: str
    citations: list[Citation] = Field(default_factory=list)


class ReportArtifact(BaseModel):
    artifact_id: str
    report_type: str
    sections: list[ReportSection]
    word_uri: str
    pdf_uri: str
```



- □ 

  **Step 4: 实现报告服务**

Create `apps/api/app/services/reporting.py`:

python



复制



下载

```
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
                    citations=[Citation(source_type="data_snapshot", source_snapshot_id=data.snapshot_id, field_names=["company_name", "industry"])],
                ),
                ReportSection(
                    title="财务分析",
                    body=f"公司净利率为{metrics.metrics['net_margin']:.0%}，现金利润比为{metrics.metrics['cash_profit_ratio']}。",
                    citations=[Citation(source_type="metrics_snapshot", source_snapshot_id=metrics.snapshot_id, field_names=["net_margin", "cash_profit_ratio"])],
                ),
                ReportSection(
                    title="估值分析",
                    body=f"目标价区间为{valuation.target_price_low}-{valuation.target_price_high}元。",
                    citations=[Citation(source_type="valuation_snapshot", source_snapshot_id=valuation.snapshot_id, field_names=["target_price_low", "target_price_high"])],
                ),
                ReportSection(title="投资建议", body=investment_view.text),
                ReportSection(title="风险提示", body="宏观需求波动、行业竞争加剧、估值假设不及预期。"),
            ],
            word_uri=f"artifacts/{data.stock_code}.docx",
            pdf_uri=f"artifacts/{data.stock_code}.pdf",
        )
        self.audit.record_event("report.generated", actor_id, "report_artifact", artifact.artifact_id, artifact.model_dump(mode="json"))
        return artifact
```



- □ 

  **Step 5: 添加报告路由占位**

Create `apps/api/api/routes/reports.py`:

python



复制



下载

```
from fastapi import APIRouter

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/template")
def get_report_template() -> dict[str, list[str]]:
    return {
        "sections": ["公司概况", "财务分析", "行业与竞争格局", "同行对比", "估值分析", "投资建议", "风险提示"]
    }
```



Modify `apps/api/app/main.py`:

python



复制



下载

```
from fastapi import FastAPI

from api.routes.reports import router as reports_router
from api.routes.tasks import router as tasks_router

app = FastAPI(title="投资研究报告智能生成系统", version="0.1.0")
app.include_router(tasks_router)
app.include_router(reports_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "investment-research-api"}
```



- □ 

  **Step 6: 运行测试确认通过**

Run: `cd apps/api && python -m pytest tests/test_reporting.py tests/test_health.py -v`
Expected: all passed。

- □ 

  **Step 7: 提交**

Run:

bash



复制



下载

```
git add apps/api/app/schemas/report.py apps/api/app/services/reporting.py apps/api/api/routes/reports.py apps/api/app/main.py apps/api/tests/test_reporting.py
 git commit -m "feat: 添加结构化报告生成"
```



------

<!-- MODIFIED: Task 8 增加了报告正文受限词扫描功能 -->

### Task 8: 实现审核预检与人工审核（含受限词扫描）

**Files:**

- Create: `apps/api/app/services/compliance.py`
- Create: `apps/api/api/routes/compliance.py`
- Modify: `apps/api/app/main.py`
- Test: `apps/api/tests/test_compliance.py`

**Interfaces:**

- Consumes: `ReportArtifact` from `app.schemas.report`。

- Produces: `ComplianceService.precheck(report: ReportArtifact) -> CompliancePrecheckResult`；`ComplianceService.review(report_id: str, reviewer_id: str, decision: str, comment: str) -> ComplianceReviewRecord`。`precheck()` 在检查章节完整性的同时，扫描报告正文中的受限词，命中时作为 `blocking` 问题输出。

- □ 

  **Step 1: 编写审核测试（含受限词扫描）**

Create `apps/api/tests/test_compliance.py`:

python



复制



下载

```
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
    """测试报告正文包含受限词时被阻断"""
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
    """测试无受限词时通过检查"""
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
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/api && python -m pytest tests/test_compliance.py -v`
Expected: FAIL with `ModuleNotFoundError`。

- □ 

  **Step 3: 实现审核服务（含受限词扫描）**

Create `apps/api/app/services/compliance.py`:

python



复制



下载

```
import re
from typing import List

from pydantic import BaseModel

from app.schemas.report import ReportArtifact
from app.services.audit import AuditService


# 复用 ModelGateway 的受限词列表（保持一致）
COMPLIANCE_SENSITIVE_PATTERNS: List[str] = [
    # 强承诺表达
    r"稳赚",
    r"必涨",
    r"保证收益",
    r"承诺回报",
    r"无风险套利",
    r"保本",
    # 规则占位表达
    r"受限示例一",
    r"坐庄",
    r"拉抬",
    r"打压",
    r"受限示例二",
    r"老鼠仓",
    # 公共议题表达
    r"政策打压",
    r"国家打压",
    r"政治干预",
    r"体制问题",
    # 不当预测
    r"必然",
    r"一定",
    r"绝对",
]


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
        self._restricted_regex = re.compile("|".join(COMPLIANCE_SENSITIVE_PATTERNS), re.IGNORECASE)

    def _scan_restricted_words(self, text: str) -> List[str]:
        """扫描文本中的受限词，返回命中列表（去重）"""
        found = self._restricted_regex.findall(text)
        return list(set(found))

    def precheck(self, report: ReportArtifact) -> CompliancePrecheckResult:
        titles = {section.title for section in report.sections}
        issues: list[ComplianceIssue] = []

        # ---- 章节完整性检查 ----
        if "风险提示" not in titles:
            issues.append(ComplianceIssue(
                code="risk_section.missing",
                severity="blocking",
                message="缺少风险提示章节"
            ))

        if "投资建议" in titles and not any(section.citations for section in report.sections if section.title == "投资建议"):
            issues.append(ComplianceIssue(
                code="rating.citation_missing",
                severity="warning",
                message="投资建议缺少显式引用链路"
            ))

        # ---- 扫描报告正文中的受限词（新增） ----
        all_text = " ".join([section.body for section in report.sections])
        found_words = self._scan_restricted_words(all_text)
        if found_words:
            issues.append(ComplianceIssue(
                code="content.restricted_words",
                severity="blocking",
                message=f"报告正文包含受限词：{', '.join(found_words)}，请修改后重新提交审核"
            ))

        result = CompliancePrecheckResult(
            report_id=report.artifact_id,
            can_submit=not any(i.severity == "blocking" for i in issues),
            issues=issues
        )

        self.audit.record_event(
            "compliance.prechecked",
            "system",
            "report_artifact",
            report.artifact_id,
            result.model_dump(mode="json")
        )
        return result

    def review(self, report_id: str, reviewer_id: str, decision: str, comment: str) -> ComplianceReviewRecord:
        record = ComplianceReviewRecord(
            report_id=report_id,
            reviewer_id=reviewer_id,
            status=decision,
            comment=comment
        )
        self.audit.record_event(
            "compliance.reviewed",
            reviewer_id,
            "report_artifact",
            report_id,
            record.model_dump(mode="json")
        )
        return record
```



- □ 

  **Step 4: 添加审核路由**

Create `apps/api/api/routes/compliance.py`:

python



复制



下载

```
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.audit import AuditService
from app.services.compliance import ComplianceReviewRecord, ComplianceService

router = APIRouter(prefix="/compliance", tags=["compliance"])
_service = ComplianceService(AuditService())


class ReviewRequest(BaseModel):
    reviewer_id: str
    decision: str
    comment: str


@router.post("/reports/{report_id}/review", response_model=ComplianceReviewRecord)
def review_report(report_id: str, request: ReviewRequest) -> ComplianceReviewRecord:
    return _service.review(report_id, request.reviewer_id, request.decision, request.comment)
```



Modify `apps/api/app/main.py`:

python



复制



下载

```
from fastapi import FastAPI

from api.routes.compliance import router as compliance_router
from api.routes.reports import router as reports_router
from api.routes.tasks import router as tasks_router

app = FastAPI(title="投资研究报告智能生成系统", version="0.1.0")
app.include_router(tasks_router)
app.include_router(reports_router)
app.include_router(compliance_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "investment-research-api"}
```



- □ 

  **Step 5: 运行测试确认通过**

Run: `cd apps/api && python -m pytest tests/test_compliance.py tests/test_health.py -v`
Expected: all passed（共 4 个测试）。

- □ 

  **Step 6: 提交**

Run:

bash



复制



下载

```
git add apps/api/app/services/compliance.py apps/api/api/routes/compliance.py apps/api/app/main.py apps/api/tests/test_compliance.py
 git commit -m "feat: 添加审核预检与人工审核（含受限词扫描）"
```



------

### Task 9: 实现前端三栏工作台静态版

**Files:**

- Create: `apps/web/src/api/types.ts`
- Create: `apps/web/src/components/Shell.tsx`
- Create: `apps/web/src/components/StageSidebar.tsx`
- Create: `apps/web/src/components/StatusBadge.tsx`
- Create: `apps/web/src/components/AuditPanel.tsx`
- Create: `apps/web/src/components/ValuationPanel.tsx`
- Create: `apps/web/src/pages/WorkbenchPage.tsx`
- Modify: `apps/web/src/App.tsx`
- Modify: `apps/web/src/styles/theme.css`
- Test: `apps/web/src/__tests__/workflow-ui.test.tsx`

**Interfaces:**

- Consumes: 无后端依赖，使用静态 mock 数据。

- Produces: `WorkbenchPage` 展示顶部任务栏、左侧阶段、中央估值确认、右侧引用/审核/追溯。

- □ 

  **Step 1: 编写前端渲染测试**

Create `apps/web/src/__tests__/workflow-ui.test.tsx`:

tsx



复制



下载

```
import { render, screen } from "@testing-library/react";
import { WorkbenchPage } from "../pages/WorkbenchPage";

test("渲染三栏阶段工作台", () => {
  render(<WorkbenchPage />);

  expect(screen.getByText("贵州茅台 公司深度报告")).toBeInTheDocument();
  expect(screen.getByText("估值确认")).toBeInTheDocument();
  expect(screen.getByText("目标价区间")).toBeInTheDocument();
  expect(screen.getByText("追溯时间线")).toBeInTheDocument();
});
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/web && npm test -- workflow-ui.test.tsx`
Expected: FAIL with module not found。

- □ 

  **Step 3: 定义前端类型**

Create `apps/web/src/api/types.ts`:

tsx



复制



下载

```
export type StageStatus = "confirmed" | "waiting_confirmation" | "pending";

export interface StageItem {
  key: string;
  title: string;
  description: string;
  status: StageStatus;
}
```



- □ 

  **Step 4: 创建 UI 组件**

Create `apps/web/src/components/StatusBadge.tsx`:

tsx



复制



下载

```
export function StatusBadge({ children, tone }: { children: string; tone: "green" | "amber" | "blue" }) {
  return <span className={`status-badge status-badge--${tone}`}>{children}</span>;
}
```



Create `apps/web/src/components/Shell.tsx`:

tsx



复制



下载

```
import { ReactNode } from "react";
import { StatusBadge } from "./StatusBadge";

export function Shell({ children }: { children: ReactNode }) {
  return (
    <main className="workbench-shell">
      <header className="topbar">
        <div>
          <p className="topbar-subtitle">A股 · 食品饮料 · 首次覆盖</p>
          <h1>贵州茅台 公司深度报告</h1>
        </div>
        <div className="topbar-actions">
          <StatusBadge tone="green">数据已确认</StatusBadge>
          <StatusBadge tone="amber">待确认估值</StatusBadge>
          <button className="button button-secondary">导出预览</button>
        </div>
      </header>
      {children}
    </main>
  );
}
```



Create `apps/web/src/components/StageSidebar.tsx`:

tsx



复制



下载

```
import { StageItem } from "../api/types";

const stages: StageItem[] = [
  { key: "data", title: "数据采集", description: "Wind/东方财富快照 V3", status: "confirmed" },
  { key: "metrics", title: "指标计算", description: "公式版本 2026.08", status: "confirmed" },
  { key: "valuation", title: "估值确认", description: "请确认核心假设", status: "waiting_confirmation" },
  { key: "view", title: "投资观点", description: "等待估值确认", status: "pending" },
  { key: "report", title: "报告生成", description: "JSON + Word/PDF", status: "pending" },
  { key: "compliance", title: "审核审核", description: "预检 + 人工审核", status: "pending" },
];

export function StageSidebar() {
  return (
    <aside className="card stage-sidebar">
      <p className="section-label">流程阶段</p>
      {stages.map((stage) => (
        <div className={`stage-item stage-item--${stage.status}`} key={stage.key}>
          <span>{stage.status === "confirmed" ? "●" : stage.status === "waiting_confirmation" ? "▶" : "○"}</span>
          <div>
            <strong>{stage.title}</strong>
            <small>{stage.description}</small>
          </div>
        </div>
      ))}
      <div className="sidebar-note">预计剩余：约 2 分 30 秒<br />当前责任人：张三（分析师）</div>
    </aside>
  );
}
```



Create `apps/web/src/components/ValuationPanel.tsx`:

tsx



复制



下载

```
export function ValuationPanel() {
  return (
    <section className="center-column">
      <div className="card">
        <div className="panel-header">
          <div>
            <p className="section-label">当前任务</p>
            <h2>估值模型与目标价确认</h2>
          </div>
          <div className="button-row">
            <button className="button button-secondary">重新计算</button>
            <button className="button button-primary">确认并进入观点生成</button>
          </div>
        </div>
        <div className="metric-grid">
          <div><span>当前价</span><strong>1,688.20</strong></div>
          <div><span>目标价区间</span><strong>1,920-2,120</strong></div>
          <div><span>隐含上涨</span><strong className="text-red">+13.7% ~ +25.6%</strong></div>
          <div><span>建议结论分级</span><strong>增持</strong></div>
        </div>
        <div className="table-card">
          <strong>估值方法对比表</strong>
          <p>DCF：目标价 2,080 · 权重 40% · WACC 8.2% · 永续增长 2.5%</p>
          <p>PE：目标价 1,960 · 权重 40% · 2027E PE 28x</p>
          <p>EV/EBITDA：目标价 2,020 · 权重 20% · 同业中位数调整</p>
        </div>
      </div>
    </section>
  );
}
```



Create `apps/web/src/components/AuditPanel.tsx`:

tsx



复制



下载

```
export function AuditPanel() {
  return (
    <aside className="right-column">
      <section className="card">
        <p className="section-label">引用与依据</p>
        <p><strong>数据源</strong><br />Wind 财务报表 API · 2026-08-11 09:42</p>
        <p><strong>公式版本</strong><br />valuation_formula_cn_a_v2026.08</p>
      </section>
      <section className="card">
        <p className="section-label">审核预检</p>
        <div className="warning-item">1 条结论分级依据待补充</div>
        <div className="success-item">风险提示章节模板已匹配</div>
        <div className="success-item">无禁用表述</div>
      </section>
      <section className="card">
        <p className="section-label">追溯时间线</p>
        <p>09:42 数据快照 V3 创建<br />09:50 指标快照 V2 确认<br />10:03 等待分析师确认</p>
      </section>
    </aside>
  );
}
```



- □ 

  **Step 5: 创建工作台页面并接入 App**

Create `apps/web/src/pages/WorkbenchPage.tsx`:

tsx



复制



下载

```
import { AuditPanel } from "../components/AuditPanel";
import { Shell } from "../components/Shell";
import { StageSidebar } from "../components/StageSidebar";
import { ValuationPanel } from "../components/ValuationPanel";

export function WorkbenchPage() {
  return (
    <Shell>
      <div className="workbench-grid">
        <StageSidebar />
        <ValuationPanel />
        <AuditPanel />
      </div>
    </Shell>
  );
}
```



Modify `apps/web/src/App.tsx`:

tsx



复制



下载

```
import { WorkbenchPage } from "./pages/WorkbenchPage";

export function App() {
  return <WorkbenchPage />;
}
```



- □ 

  **Step 6: 更新主题样式**

Append to `apps/web/src/styles/theme.css`:

css



复制



下载

```
.workbench-shell {
  min-height: 100vh;
  background: #f8fafc;
}

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 18px 24px;
  color: white;
  background: linear-gradient(90deg, #0f172a, #1e3a8a);
}

.topbar h1 {
  margin: 4px 0 0;
  font-size: 22px;
}

.topbar-subtitle,
.section-label {
  margin: 0;
  color: #64748b;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.topbar .topbar-subtitle {
  color: rgba(255, 255, 255, 0.72);
}

.topbar-actions,
.button-row {
  display: flex;
  gap: 10px;
  align-items: center;
}

.workbench-grid {
  display: grid;
  grid-template-columns: 260px minmax(560px, 1fr) 320px;
  gap: 16px;
  padding: 16px;
}

.card {
  border-radius: 16px;
  background: white;
  padding: 16px;
  box-shadow: 0 12px 30px rgba(15, 23, 42, 0.08);
}

.status-badge {
  border-radius: 999px;
  padding: 6px 12px;
  font-size: 12px;
  font-weight: 700;
}

.status-badge--green { background: #16a34a; color: white; }
.status-badge--amber { background: #f59e0b; color: white; }
.status-badge--blue { background: #2563eb; color: white; }

.button {
  border: 0;
  border-radius: 10px;
  padding: 9px 12px;
  font-weight: 700;
  cursor: pointer;
}

.button-primary { background: #2563eb; color: white; }
.button-secondary { background: white; color: #1e3a8a; border: 1px solid #dbeafe; }

.stage-sidebar,
.right-column,
.center-column {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.stage-item {
  display: flex;
  gap: 10px;
  margin-top: 10px;
  padding: 10px;
  border-radius: 12px;
  color: #475569;
}

.stage-item strong,
.stage-item small {
  display: block;
}

.stage-item--confirmed span { color: #16a34a; }
.stage-item--waiting_confirmation { background: #eff6ff; border: 1px solid #bfdbfe; color: #1d4ed8; }
.stage-item--pending span { color: #cbd5e1; }

.sidebar-note,
.table-card {
  margin-top: 16px;
  padding: 12px;
  border-radius: 12px;
  background: #f1f5f9;
  color: #475569;
}

.panel-header {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  align-items: flex-start;
}

.metric-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
  margin: 16px 0;
}

.metric-grid div {
  padding: 12px;
  border-radius: 12px;
  background: #f8fafc;
}

.metric-grid span,
.metric-grid strong {
  display: block;
}

.text-red { color: #dc2626; }
.warning-item,
.success-item {
  margin-top: 8px;
  padding: 9px;
  border-radius: 10px;
  font-size: 13px;
}
.warning-item { background: #fef3c7; color: #92400e; }
.success-item { background: #dcfce7; color: #166534; }
```



- □ 

  **Step 7: 运行前端测试**

Run: `cd apps/web && npm test -- workflow-ui.test.tsx`
Expected: PASS。

- □ 

  **Step 8: 提交**

Run:

bash



复制



下载

```
git add apps/web/src
 git commit -m "feat: 添加三栏阶段工作台界面"
```



------

### Task 10: 实现前端任务列表、创建页与审核页静态版

**Files:**

- Create: `apps/web/src/pages/TaskListPage.tsx`
- Create: `apps/web/src/pages/CreateTaskPage.tsx`
- Create: `apps/web/src/pages/ReportPreviewPage.tsx`
- Create: `apps/web/src/pages/ComplianceReviewPage.tsx`
- Create: `apps/web/src/components/CompliancePanel.tsx`
- Create: `apps/web/src/components/ReportSections.tsx`
- Modify: `apps/web/src/App.tsx`
- Test: `apps/web/src/__tests__/pages.test.tsx`

**Interfaces:**

- Consumes: 静态页面组件。

- Produces: 用 `window.location.hash` 实现轻量导航：`#/tasks`、`#/create`、`#/workbench`、`#/report`、`#/compliance`。

- □ 

  **Step 1: 编写页面存在性测试**

Create `apps/web/src/__tests__/pages.test.tsx`:

tsx



复制



下载

```
import { render, screen } from "@testing-library/react";
import { TaskListPage } from "../pages/TaskListPage";
import { CreateTaskPage } from "../pages/CreateTaskPage";
import { ComplianceReviewPage } from "../pages/ComplianceReviewPage";


test("任务列表展示股票任务", () => {
  render(<TaskListPage />);
  expect(screen.getByText("600519 贵州茅台")).toBeInTheDocument();
});

test("任务创建页展示股票代码输入", () => {
  render(<CreateTaskPage />);
  expect(screen.getByLabelText("股票代码")).toBeInTheDocument();
});

test("审核审核页展示通过与打回操作", () => {
  render(<ComplianceReviewPage />);
  expect(screen.getByText("通过审核")).toBeInTheDocument();
  expect(screen.getByText("打回报告")).toBeInTheDocument();
});
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/web && npm test -- pages.test.tsx`
Expected: FAIL with module not found。

- □ 

  **Step 3: 创建页面组件**

Create `apps/web/src/pages/TaskListPage.tsx`:

tsx



复制



下载

```
export function TaskListPage() {
  return (
    <main className="app-shell">
      <section className="card">
        <h1>任务列表</h1>
        <div className="table-card">600519 贵州茅台 · 估值确认中 · 当前责任人：张三</div>
        <div className="table-card">000858 五粮液 · 审核审核中 · 当前责任人：李四</div>
      </section>
    </main>
  );
}
```



Create `apps/web/src/pages/CreateTaskPage.tsx`:

tsx



复制



下载

```
export function CreateTaskPage() {
  return (
    <main className="app-shell">
      <section className="card">
        <h1>创建公司深度报告任务</h1>
        <label htmlFor="stock-code">股票代码</label>
        <input id="stock-code" className="input" placeholder="例如 600519" />
        <button className="button button-primary">创建任务</button>
      </section>
    </main>
  );
}
```



Create `apps/web/src/components/ReportSections.tsx`:

tsx



复制



下载

```
const sections = ["公司概况", "财务分析", "行业与竞争格局", "同行对比", "估值分析", "投资建议", "风险提示"];

export function ReportSections() {
  return (
    <div className="card">
      <h2>报告章节</h2>
      {sections.map((section) => <div className="table-card" key={section}>{section} · 已绑定引用链路</div>)}
    </div>
  );
}
```



Create `apps/web/src/pages/ReportPreviewPage.tsx`:

tsx



复制



下载

```
import { ReportSections } from "../components/ReportSections";

export function ReportPreviewPage() {
  return (
    <main className="app-shell">
      <ReportSections />
      <button className="button button-primary">导出 Word/PDF</button>
    </main>
  );
}
```



Create `apps/web/src/components/CompliancePanel.tsx`:

tsx



复制



下载

```
export function CompliancePanel() {
  return (
    <section className="card">
      <h2>审核预检结果</h2>
      <div className="warning-item">结论分级依据待补充</div>
      <div className="success-item">风险提示章节已匹配</div>
    </section>
  );
}
```



Create `apps/web/src/pages/ComplianceReviewPage.tsx`:

tsx



复制



下载

```
import { CompliancePanel } from "../components/CompliancePanel";

export function ComplianceReviewPage() {
  return (
    <main className="app-shell">
      <CompliancePanel />
      <div className="button-row">
        <button className="button button-primary">通过审核</button>
        <button className="button button-danger">打回报告</button>
      </div>
    </main>
  );
}
```



- □ 

  **Step 4: 添加轻量导航**

Modify `apps/web/src/App.tsx`:

tsx



复制



下载

```
import { ComplianceReviewPage } from "./pages/ComplianceReviewPage";
import { CreateTaskPage } from "./pages/CreateTaskPage";
import { ReportPreviewPage } from "./pages/ReportPreviewPage";
import { TaskListPage } from "./pages/TaskListPage";
import { WorkbenchPage } from "./pages/WorkbenchPage";

export function App() {
  const hash = window.location.hash || "#/workbench";
  if (hash === "#/tasks") return <TaskListPage />;
  if (hash === "#/create") return <CreateTaskPage />;
  if (hash === "#/report") return <ReportPreviewPage />;
  if (hash === "#/compliance") return <ComplianceReviewPage />;
  return <WorkbenchPage />;
}
```



Append to `apps/web/src/styles/theme.css`:

css



复制



下载

```
.input {
  display: block;
  width: 320px;
  margin: 8px 0 16px;
  padding: 10px 12px;
  border: 1px solid #cbd5e1;
  border-radius: 10px;
}

.button-danger {
  background: #dc2626;
  color: white;
}
```



- □ 

  **Step 5: 运行测试确认通过**

Run: `cd apps/web && npm test -- pages.test.tsx workflow-ui.test.tsx`
Expected: all passed。

- □ 

  **Step 6: 提交**

Run:

bash



复制



下载

```
git add apps/web/src
 git commit -m "feat: 添加任务与审核页面"
```



------

### Task 11: 联通前后端 API 客户端与主流程演示

**Files:**

- Create: `apps/web/src/api/client.ts`
- Modify: `apps/web/src/pages/CreateTaskPage.tsx`
- Modify: `apps/web/src/pages/WorkbenchPage.tsx`
- Test: `apps/web/src/__tests__/api-client.test.ts`

**Interfaces:**

- Consumes: `POST /tasks` and `POST /tasks/{task_id}/stages/{stage}/confirm`。

- Produces: `createTask(stockCode: string, actorId: string): Promise<ReportTaskDto>`；`confirmStage(taskId: string, stage: string, actorId: string): Promise<ReportTaskDto>`。

- □ 

  **Step 1: 编写 API 客户端测试**

Create `apps/web/src/__tests__/api-client.test.ts`:

ts



复制



下载

```
import { createTask } from "../api/client";

test("createTask 调用后端任务接口", async () => {
  const calls: RequestInfo[] = [];
  globalThis.fetch = (async (input: RequestInfo) => {
    calls.push(input);
    return new Response(JSON.stringify({ task_id: "task_001", stock_code: "600519", current_stage: "data_collection", stage_statuses: {} }), { status: 200 });
  }) as typeof fetch;

  const task = await createTask("600519", "analyst-001");

  expect(calls[0].toString()).toContain("/tasks");
  expect(task.stock_code).toBe("600519");
});
```



- □ 

  **Step 2: 运行测试确认失败**

Run: `cd apps/web && npm test -- api-client.test.ts`
Expected: FAIL with module not found。

- □ 

  **Step 3: 实现 API 客户端**

Create `apps/web/src/api/client.ts`:

ts



复制



下载

```
export interface ReportTaskDto {
  task_id: string;
  stock_code: string;
  current_stage: string;
  stage_statuses: Record<string, string>;
}

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

export async function createTask(stockCode: string, actorId: string): Promise<ReportTaskDto> {
  const response = await fetch(`${API_BASE}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ stock_code: stockCode, actor_id: actorId }),
  });
  if (!response.ok) throw new Error("创建任务失败");
  return response.json();
}

export async function confirmStage(taskId: string, stage: string, actorId: string): Promise<ReportTaskDto> {
  const response = await fetch(`${API_BASE}/tasks/${taskId}/stages/${stage}/confirm`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ actor_id: actorId }),
  });
  if (!response.ok) throw new Error("确认阶段失败");
  return response.json();
}
```



- □ 

  **Step 4: 在创建页接入 createTask**

Modify `apps/web/src/pages/CreateTaskPage.tsx`:

tsx



复制



下载

```
import { useState } from "react";
import { createTask } from "../api/client";

export function CreateTaskPage() {
  const [stockCode, setStockCode] = useState("600519");
  const [message, setMessage] = useState("");

  async function handleCreate() {
    const task = await createTask(stockCode, "analyst-001");
    setMessage(`任务已创建：${task.task_id}`);
  }

  return (
    <main className="app-shell">
      <section className="card">
        <h1>创建公司深度报告任务</h1>
        <label htmlFor="stock-code">股票代码</label>
        <input id="stock-code" className="input" value={stockCode} onChange={(event) => setStockCode(event.target.value)} />
        <button className="button button-primary" onClick={handleCreate}>创建任务</button>
        {message && <p>{message}</p>}
      </section>
    </main>
  );
}
```



- □ 

  **Step 5: 运行前端测试**

Run: `cd apps/web && npm test -- api-client.test.ts pages.test.tsx workflow-ui.test.tsx`
Expected: all passed。

- □ 

  **Step 6: 提交**

Run:

bash



复制



下载

```
git add apps/web/src
 git commit -m "feat: 联通前端任务 API"
```



------

### Task 12: 端到端验收脚本与文档

**Files:**

- Create: `apps/web/src/e2e/report-flow.spec.ts`
- Modify: `README.md`
- Test: `apps/api/tests/test_workflow.py`、`apps/api/tests/test_reporting.py`、`apps/web/src/__tests__/*.test.*`

**Interfaces:**

- Consumes: 已实现后端健康检查、任务 API、前端页面。

- Produces: 一套可执行验收命令，验证公司深度报告首版闭环的关键路径。

- □ 

  **Step 1: 编写 E2E 用例**

Create `apps/web/src/e2e/report-flow.spec.ts`:

ts



复制



下载

```
import { test, expect } from "@playwright/test";

test("展示公司深度报告三栏工作台", async ({ page }) => {
  await page.goto("http://127.0.0.1:5173/#/workbench");
  await expect(page.getByText("贵州茅台 公司深度报告")).toBeVisible();
  await expect(page.getByText("估值确认")).toBeVisible();
  await expect(page.getByText("审核预检")).toBeVisible();
  await expect(page.getByText("追溯时间线")).toBeVisible();
});
```



- □ 

  **Step 2: 更新 README 验收命令**

Append to `README.md`:

markdown



复制



下载

```
## 首版验收

后端测试：

```bash
cd apps/api
python -m pytest -v
```



前端测试：

bash



复制



下载

```
cd apps/web
npm test
npm run build
```



本地联调：

bash



复制



下载

```
cd apps/api
uvicorn app.main:app --reload
```



另开终端：

bash



复制



下载

```
cd apps/web
npm run dev
```



浏览器访问：

- `http://127.0.0.1:5173/#/workbench`
- `http://127.0.0.1:5173/#/create`
- `http://127.0.0.1:5173/#/compliance`

text



复制



下载

```
- [ ] **Step 3: 运行后端全量测试**

Run: `cd apps/api && python -m pytest -v`
Expected: all passed。

- [ ] **Step 4: 运行前端测试与构建**

Run: `cd apps/web && npm test && npm run build`
Expected: tests passed and build succeeded。

- [ ] **Step 5: 人工验收**

Run:

```bash
cd apps/api
uvicorn app.main:app --reload
```



Open another terminal:

bash



复制



下载

```
cd apps/web
npm run dev
```



Open: `http://127.0.0.1:5173/#/workbench`
Expected: 页面呈现现代金融 SaaS 风格三栏工作台，包含顶部任务栏、阶段导航、估值确认、引用依据、审核预检和追溯时间线。

- □ 

  **Step 6: 提交**

Run:

bash



复制



下载

```
git add README.md apps/web/src/e2e/report-flow.spec.ts
 git commit -m "test: 添加首版验收说明"
```



------

## Self-Review

### Spec coverage

- 公司深度报告：Task 7 报告章节、Task 9-10 前端页面覆盖。
- API + 人工补充：Task 4 覆盖模拟 API 数据源和人工补充输入。
- 分阶段确认：Task 3 工作流阶段门禁覆盖。
- 结构化 JSON + Word/PDF：Task 7 覆盖结构化报告模型和导出 URI，占位适配 Word/PDF。
- 全链路追溯：Task 2 追溯服务，Task 3-8 写入关键追溯事件。
- 混合模型路由：Task 6 覆盖受限任务必须本地模型，并增加本地受限词预检。
- 分析师 + 审核员：Task 8、Task 10 覆盖分析师流程和审核审核动作。
- 审核预检 + 人工审核：Task 8 覆盖阻断项、警告项、受限词扫描和审核记录。
- 视觉风格：Task 9 覆盖深色顶部栏、浅灰背景、白色卡片、圆角、阴影和蓝色主色。

### Placeholder scan

计划未包含 TBD、TODO、implement later、fill in details。所有代码步骤均给出具体文件路径和代码块。

### Type consistency

- `AuditService.record_event(...)` 在 Task 2 定义，Task 3-8 按同一签名使用。
- `DataSnapshot` 在 Task 4 定义，Task 5 和 Task 7 按同一路径导入。
- `MetricsSnapshot`、`ValuationSnapshot` 在 Task 5 定义，Task 7 按同一路径导入。
- `ReportArtifact` 在 Task 7 定义，Task 8 按同一路径导入。
- 前端 `WorkbenchPage` 在 Task 9 定义，Task 10 轻量路由按同一路径导入。
- `SensitiveWordError` 在 Task 6 定义，`ComplianceService` 在 Task 8 独立维护受限词列表，保持与 Task 6 一致。
