import { useState } from "react";
import { createTask } from "../api/client";

export function CreateTaskPage() {
  const [stockCode, setStockCode] = useState("600519");
  const [message, setMessage] = useState("");

  async function handleCreate() {
    const task = await createTask(stockCode, "analyst-001");
    setMessage(`任务已创建：${task.task_id}`);
  }

  return (
    <main className="app-shell">
      <section className="card">
        <h1>创建公司深度报告任务</h1>
        <label htmlFor="stock-code">股票代码</label>
        <input
          id="stock-code"
          className="input"
          value={stockCode}
          onChange={(event) => setStockCode(event.target.value)}
        />
        <button className="button button-primary" onClick={handleCreate}>创建任务</button>
        {message && <p>{message}</p>}
      </section>
    </main>
  );
}
