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

```bash
cd apps/web
npm install
npm run dev
```

## 验证

后端：

```bash
cd apps/api
python -m pytest
```

前端：

```bash
cd apps/web
npm run lint
npm run test
```

## 首版验收

后端测试：

```bash
cd apps/api
python -m pytest -v
```

前端测试：

```bash
cd apps/web
npm test
npm run build
```

本地联调：

```bash
cd apps/api
uvicorn app.main:app --reload
```

另开终端：

```bash
cd apps/web
npm run dev
```

浏览器访问：

- `http://127.0.0.1:5173/#/workbench`
- `http://127.0.0.1:5173/#/create`
- `http://127.0.0.1:5173/#/compliance`

人工验收预期：页面呈现现代金融 SaaS 风格三栏工作台，包含顶部任务栏、阶段导航、估值确认、引用依据、审核预检和追溯时间线。
