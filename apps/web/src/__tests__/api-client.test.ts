import { createTask } from "../api/client";

test("createTask 调用后端任务接口", async () => {
  const calls: RequestInfo[] = [];
  globalThis.fetch = (async (input: RequestInfo) => {
    calls.push(input);
    return new Response(
      JSON.stringify({
        task_id: "task_001",
        stock_code: "600519",
        current_stage: "data_collection",
        stage_statuses: {},
      }),
      { status: 200 },
    );
  }) as typeof fetch;

  const task = await createTask("600519", "analyst-001");

  expect(calls[0].toString()).toContain("/tasks");
  expect(task.stock_code).toBe("600519");
});
