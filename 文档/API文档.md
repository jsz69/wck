# API 文档

版本：v0.1.0  
日期：2026-08-12  
项目：投资研究报告智能生成系统

## 1. 文档说明

本文档基于当前代码实现整理，覆盖首版已接入的 FastAPI 后端接口、前端调用方式、请求/响应结构和后续扩展方向。

当前后端入口：`apps/api/app/main.py`  
当前前端客户端：`apps/web/src/api/client.ts`

## 2. 服务信息

- 服务名称：投资研究报告智能生成系统后端
- 框架：FastAPI
- 当前版本：`0.1.0`
- 默认本地地址：`http://127.0.0.1:8000`
- 前端默认读取地址：`VITE_API_BASE_URL`，未配置时使用 `http://127.0.0.1:8000`

## 3. 通用约定

### 3.1 请求格式

- 请求体使用 JSON。
- 请求头建议包含：`Content-Type: application/json`。
- 当前首版暂未实现登录鉴权，`actor_id`、`reviewer_id` 由请求体显式传入。

### 3.2 响应格式

- FastAPI 根据 Pydantic 模型自动返回 JSON。
- 当前尚未实现统一错误响应包装。
- 后续建议统一返回：

```json
{
  "code": "stage.out_of_order",
  "message": "当前阶段尚未轮到确认"
}
```

### 3.3 阶段枚举

```text
data_collection       数据采集
metrics_calculation   指标计算
valuation             估值建模
investment_view       投资观点
report_generation     报告生成
compliance_review     审核确认
```

### 3.4 阶段状态枚举

```text
pending
running
waiting_confirmation
confirmed
failed
rejected
completed
```

## 4. 健康检查

### GET `/health`

用于确认后端服务是否启动。

#### 响应示例

```json
{
  "status": "ok",
  "service": "investment-research-api"
}
```

## 5. 任务接口

### POST `/tasks`

创建公司深度报告任务。

#### 请求体

```json
{
  "stock_code": "600519",
  "actor_id": "analyst-001"
}
```

#### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|---|---|---:|---|
| `stock_code` | string | 是 | 股票代码 |
| `actor_id` | string | 是 | 操作人 ID |

#### 响应示例

```json
{
  "task_id": "task_xxxxx",
  "stock_code": "600519",
  "creator_id": "analyst-001",
  "current_stage": "data_collection",
  "stage_statuses": {
    "data_collection": "waiting_confirmation",
    "metrics_calculation": "pending",
    "valuation": "pending",
    "investment_view": "pending",
    "report_generation": "pending",
    "compliance_review": "pending"
  },
  "confirmed_stages": []
}
```

#### 当前实现说明

- 创建任务后，系统生成 `task_id`。
- 首个阶段 `data_collection` 自动进入 `waiting_confirmation`。
- 其他阶段为 `pending`。
- 系统写入追溯事件：`task.created`。

### POST `/tasks/{task_id}/stages/{stage}/confirm`

确认当前阶段并推进到下一阶段。

#### 路径参数

| 参数 | 类型 | 说明 |
|---|---|---|
| `task_id` | string | 任务 ID |
| `stage` | string | 当前要确认的阶段 |

#### 请求体

```json
{
  "actor_id": "analyst-001"
}
```

#### 响应示例

```json
{
  "task_id": "task_xxxxx",
  "stock_code": "600519",
  "creator_id": "analyst-001",
  "current_stage": "metrics_calculation",
  "stage_statuses": {
    "data_collection": "confirmed",
    "metrics_calculation": "waiting_confirmation",
    "valuation": "pending",
    "investment_view": "pending",
    "report_generation": "pending",
    "compliance_review": "pending"
  },
  "confirmed_stages": ["data_collection"]
}
```

#### 当前业务规则

- 只能确认 `current_stage`。
- 阶段状态必须为 `waiting_confirmation`。
- 确认成功后写入 `stage.confirmed` 追溯事件。
- 如果存在下一阶段，下一阶段进入 `waiting_confirmation`。

#### 可能错误

| 错误码 | 说明 |
|---|---|
| `task.not_found` | 任务不存在 |
| `stage.out_of_order` | 当前阶段尚未轮到确认 |
| `stage.invalid_status` | 当前阶段不允许确认 |

## 6. 报告接口

### GET `/reports/template`

获取公司深度报告章节模板。

#### 响应示例

```json
{
  "sections": [
    "公司概况",
    "财务分析",
    "行业与竞争格局",
    "同行对比",
    "估值分析",
    "投资建议",
    "风险提示"
  ]
}
```

#### 当前实现说明

- 当前只返回固定章节模板。
- 结构化报告生成逻辑位于 `ReportingService.generate_report()`，尚未开放生成接口。

## 7. 审核接口

### POST `/compliance/reports/{report_id}/review`

提交人工审核结果。

#### 路径参数

| 参数 | 类型 | 说明 |
|---|---|---|
| `report_id` | string | 报告产物 ID |

#### 请求体

```json
{
  "reviewer_id": "reviewer-001",
  "decision": "approved",
  "comment": "通过审核"
}
```

#### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|---|---|---:|---|
| `reviewer_id` | string | 是 | 审核员 ID |
| `decision` | string | 是 | 审核结论，建议值为 `approved` 或 `rejected` |
| `comment` | string | 是 | 审核意见 |

#### 响应示例

```json
{
  "report_id": "report_600519_xxxxx",
  "reviewer_id": "reviewer-001",
  "status": "approved",
  "comment": "通过审核"
}
```

#### 当前实现说明

- 当前接口记录审核结果。
- 系统写入追溯事件：`compliance.reviewed`。
- 审核预检服务已实现，但当前尚未开放独立 API。

## 8. 前端已接入接口

当前前端已接入：

| 前端函数 | 后端接口 | 说明 |
|---|---|---|
| `createTask(stockCode, actorId)` | `POST /tasks` | 创建报告任务 |
| `confirmStage(taskId, stage, actorId)` | `POST /tasks/{task_id}/stages/{stage}/confirm` | 确认阶段 |

当前创建页已调用 `createTask()`。阶段确认接口已封装，但工作台阶段按钮尚未全面接入真实任务状态。

## 9. 后续建议接口

### 9.1 任务查询

```text
GET /tasks
GET /tasks/{task_id}
```

用于任务列表页和工作台动态渲染。

### 9.2 数据采集

```text
POST /tasks/{task_id}/data-snapshots
GET /tasks/{task_id}/data-snapshots
```

用于拉取数据、人工补充、生成版本化数据快照。

### 9.3 指标与估值

```text
POST /tasks/{task_id}/metrics/calculate
POST /tasks/{task_id}/valuations/calculate
```

用于生成指标快照、同行对比和估值结果。

### 9.4 报告生成

```text
POST /tasks/{task_id}/reports
GET /reports/{report_id}
GET /reports/{report_id}/download.docx
GET /reports/{report_id}/download.pdf
```

用于结构化报告生成、预览与下载。

### 9.5 审核预检

```text
POST /reports/{report_id}/precheck
POST /compliance/reports/{report_id}/review
```

用于规则预检、受限词扫描和人工审核流转。

## 10. 当前限制

- 暂未实现登录、权限和会话体系。
- 暂未实现任务持久化，任务服务当前以内存状态为主。
- 暂未开放数据采集、指标计算、模型生成、报告生成的 HTTP API。
- Word/PDF 当前为 URI 占位，尚未生成真实文件。
- 错误响应尚未统一转换为标准 JSON。
