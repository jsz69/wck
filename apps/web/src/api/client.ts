export interface ReportTaskDto {
  task_id: string;
  stock_code: string;
  current_stage: string;
  stage_statuses: Record<string, string>;
}

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

export async function createTask(stockCode: string, actorId: string): Promise<ReportTaskDto> {
  const response = await fetch(`${API_BASE}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ stock_code: stockCode, actor_id: actorId }),
  });
  if (!response.ok) throw new Error("创建任务失败");
  return response.json();
}

export async function confirmStage(
  taskId: string,
  stage: string,
  actorId: string,
): Promise<ReportTaskDto> {
  const response = await fetch(`${API_BASE}/tasks/${taskId}/stages/${stage}/confirm`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ actor_id: actorId }),
  });
  if (!response.ok) throw new Error("确认阶段失败");
  return response.json();
}
