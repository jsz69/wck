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
