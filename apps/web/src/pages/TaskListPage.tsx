export function TaskListPage() {
  return (
    <main className="app-shell">
      <section className="card">
        <div className="panel-header">
          <h1>任务列表</h1>
          <button className="button button-primary" onClick={() => { window.location.hash = "#/create"; }}>新建任务</button>
        </div>
        <button className="table-card clickable-card" onClick={() => { window.location.hash = "#/workbench"; }}>
          <strong>600519 贵州茅台</strong><br />估值确认中 · 当前责任人：张三
        </button>
        <button className="table-card clickable-card" onClick={() => { window.location.hash = "#/compliance"; }}>
          <strong>000858 五粮液</strong><br />审核确认中 · 当前责任人：李四
        </button>
      </section>
    </main>
  );
}
