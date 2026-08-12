import "@testing-library/jest-dom";
import { render, screen } from "@testing-library/react";
import { TaskListPage } from "../pages/TaskListPage";
import { CreateTaskPage } from "../pages/CreateTaskPage";
import { ComplianceReviewPage } from "../pages/ComplianceReviewPage";


test("任务列表展示股票任务", () => {
  render(<TaskListPage />);
  expect(screen.getByText("600519 贵州茅台")).toBeInTheDocument();
});

test("任务创建页展示股票代码输入", () => {
  render(<CreateTaskPage />);
  expect(screen.getByLabelText("股票代码")).toBeInTheDocument();
});

test("审核审核页展示通过与打回操作", () => {
  render(<ComplianceReviewPage />);
  expect(screen.getByText("通过审核")).toBeInTheDocument();
  expect(screen.getByText("打回报告")).toBeInTheDocument();
});
