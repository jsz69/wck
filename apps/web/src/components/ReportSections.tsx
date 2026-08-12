const sections = ["公司概况", "财务分析", "行业与竞争格局", "同行对比", "估值分析", "投资建议", "风险提示"];

export function ReportSections() {
  return (
    <div className="card">
      <h2>报告章节</h2>
      {sections.map((section) => <div className="table-card" key={section}>{section} · 已绑定引用链路</div>)}
    </div>
  );
}
