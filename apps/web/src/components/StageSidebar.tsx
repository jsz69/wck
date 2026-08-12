import { StageItem } from "../api/types";

const stages: StageItem[] = [
  { key: "data", title: "数据采集", description: "Wind/东方财富快照 V3", status: "confirmed" },
  { key: "metrics", title: "指标计算", description: "公式版本 2026.08", status: "confirmed" },
  { key: "valuation", title: "估值确认", description: "请确认核心假设", status: "waiting_confirmation" },
  { key: "view", title: "投资观点", description: "等待估值确认", status: "pending" },
  { key: "report", title: "报告生成", description: "JSON + Word/PDF", status: "pending" },
  { key: "compliance", title: "审核确认", description: "预检 + 人工审核", status: "pending" },
];

function handleStageClick(stage: StageItem) {
  if (stage.key === "report") {
    window.location.hash = "#/report";
    return;
  }
  if (stage.key === "compliance") {
    window.location.hash = "#/compliance";
    return;
  }
  window.dispatchEvent(new CustomEvent("demo-toast", { detail: `${stage.title}：${stage.description}` }));
}

export function StageSidebar() {
  return (
    <aside className="card stage-sidebar">
      <p className="section-label">流程阶段</p>
      {stages.map((stage) => (
        <button
          className={`stage-item stage-item--${stage.status}`}
          key={stage.key}
          onClick={() => handleStageClick(stage)}
          type="button"
        >
          <span>{stage.status === "confirmed" ? "●" : stage.status === "waiting_confirmation" ? "▶" : "○"}</span>
          <div>
            <strong>{stage.title}</strong>
            <small>{stage.description}</small>
          </div>
        </button>
      ))}
      <div className="sidebar-note">预计剩余：约 2 分 30 秒<br />当前责任人：张三（分析师）</div>
    </aside>
  );
}
