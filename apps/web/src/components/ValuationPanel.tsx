import { useState } from "react";

export function ValuationPanel() {
  const [message, setMessage] = useState("等待分析师确认估值假设");

  function recalculate() {
    setMessage("已重新计算：目标价区间更新为 1,925-2,126");
  }

  function confirmValuation() {
    setMessage("估值已确认，正在进入观点生成阶段");
    window.dispatchEvent(new CustomEvent("demo-toast", { detail: "估值已确认，观点生成任务已排队" }));
  }

  return (
    <section className="center-column">
      <div className="card">
        <div className="panel-header">
          <div>
            <p className="section-label">当前任务</p>
            <h2>估值模型与目标价确认</h2>
          </div>
          <div className="button-row">
            <button className="button button-secondary" onClick={recalculate}>重新计算</button>
            <button className="button button-primary" onClick={confirmValuation}>确认并进入观点生成</button>
          </div>
        </div>
        <div className="metric-grid">
          <div><span>当前价</span><strong>1,688.20</strong></div>
          <div><span>目标价区间</span><strong>1,920-2,120</strong></div>
          <div><span>隐含上涨</span><strong className="text-red">+13.7% ~ +25.6%</strong></div>
          <div><span>建议结论分级</span><strong>增持</strong></div>
        </div>
        <p className="inline-feedback">{message}</p>
        <div className="table-card">
          <strong>估值方法对比表</strong>
          <p>DCF：目标价 2,080 · 权重 40% · WACC 8.2% · 永续增长 2.5%</p>
          <p>PE：目标价 1,960 · 权重 40% · 2027E PE 28x</p>
          <p>EV/EBITDA：目标价 2,020 · 权重 20% · 同业中位数调整</p>
        </div>
      </div>
    </section>
  );
}
