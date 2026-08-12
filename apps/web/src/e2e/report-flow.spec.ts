import { test, expect } from "@playwright/test";

test("展示公司深度报告三栏工作台", async ({ page }) => {
  await page.goto("http://127.0.0.1:5173/#/workbench");
  await expect(page.getByText("贵州茅台 公司深度报告")).toBeVisible();
  await expect(page.getByText("估值确认")).toBeVisible();
  await expect(page.getByText("审核预检")).toBeVisible();
  await expect(page.getByText("追溯时间线")).toBeVisible();
});
