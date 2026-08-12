from fastapi import APIRouter

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/template")
def get_report_template() -> dict[str, list[str]]:
    return {
        "sections": ["公司概况", "财务分析", "行业与竞争格局", "同行对比", "估值分析", "投资建议", "风险提示"]
    }
