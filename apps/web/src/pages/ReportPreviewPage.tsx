import { useState } from "react";
import { ReportSections } from "../components/ReportSections";

export function ReportPreviewPage() {
  const [message, setMessage] = useState("报告预览已生成");

  return (
    <main className="app-shell">
      <ReportSections />
      <div className="button-row">
        <button className="button button-primary" onClick={() => setMessage("已生成导出任务：Word/PDF")}>导出 Word/PDF</button>
        <button className="button button-secondary" onClick={() => { window.location.hash = "#/compliance"; }}>提交审核</button>
        <button className="button button-secondary" onClick={() => { window.location.hash = "#/workbench"; }}>返回工作台</button>
      </div>
      <p className="inline-feedback">{message}</p>
    </main>
  );
}
