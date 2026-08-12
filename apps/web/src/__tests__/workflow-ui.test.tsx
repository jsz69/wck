import "@testing-library/jest-dom";
import { render, screen } from "@testing-library/react";
import { WorkbenchPage } from "../pages/WorkbenchPage";

test("渲染三栏阶段工作台", () => {
  render(<WorkbenchPage />);

  expect(screen.getByText("贵州茅台 公司深度报告")).toBeInTheDocument();
  expect(screen.getByText("估值确认")).toBeInTheDocument();
  expect(screen.getByText("目标价区间")).toBeInTheDocument();
  expect(screen.getByText("追溯时间线")).toBeInTheDocument();
});
