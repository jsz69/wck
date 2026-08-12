import { ReactNode } from "react";
import { StatusBadge } from "./StatusBadge";

function navigate(hash: string) {
  window.location.hash = hash;
}

export function Shell({ children }: { children: ReactNode }) {
  return (
    <main className="workbench-shell">
      <header className="topbar">
        <button className="topbar-title" onClick={() => navigate("#/tasks")} title="返回任务列表">
          <p className="topbar-subtitle">A股 · 食品饮料 · 首次覆盖</p>
          <h1>贵州茅台 公司深度报告</h1>
        </button>
        <nav className="topbar-actions" aria-label="页面导航">
          <button className="nav-link" onClick={() => navigate("#/tasks")}>任务列表</button>
          <button className="nav-link" onClick={() => navigate("#/create")}>新建任务</button>
          <StatusBadge tone="green">数据已确认</StatusBadge>
          <StatusBadge tone="amber">待确认估值</StatusBadge>
          <button className="button button-secondary" onClick={() => navigate("#/report")}>导出预览</button>
        </nav>
      </header>
      {children}
    </main>
  );
}
