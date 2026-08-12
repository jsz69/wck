import { useState } from "react";
import { CompliancePanel } from "../components/CompliancePanel";

export function ComplianceReviewPage() {
  const [message, setMessage] = useState("等待审核员处理");

  return (
    <main className="app-shell">
      <CompliancePanel />
      <div className="button-row">
        <button className="button button-primary" onClick={() => setMessage("审核已通过，报告可导出")}>通过审核</button>
        <button className="button button-danger" onClick={() => setMessage("报告已打回，等待分析师修改")}>打回报告</button>
        <button className="button button-secondary" onClick={() => { window.location.hash = "#/workbench"; }}>返回工作台</button>
      </div>
      <p className="inline-feedback">{message}</p>
    </main>
  );
}
