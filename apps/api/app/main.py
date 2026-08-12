from fastapi import FastAPI

from app.api.routes.compliance import router as compliance_router
from app.api.routes.reports import router as reports_router
from app.api.routes.tasks import router as tasks_router

app = FastAPI(title="投资研究报告智能生成系统", version="0.1.0")
app.include_router(tasks_router)
app.include_router(reports_router)
app.include_router(compliance_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "investment-research-api"}
