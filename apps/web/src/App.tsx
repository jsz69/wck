import { useEffect, useState } from "react";
import { ComplianceReviewPage } from "./pages/ComplianceReviewPage";
import { CreateTaskPage } from "./pages/CreateTaskPage";
import { ReportPreviewPage } from "./pages/ReportPreviewPage";
import { TaskListPage } from "./pages/TaskListPage";
import { WorkbenchPage } from "./pages/WorkbenchPage";

export function App() {
  const [hash, setHash] = useState(window.location.hash || "#/workbench");

  useEffect(() => {
    const handleHashChange = () => setHash(window.location.hash || "#/workbench");
    window.addEventListener("hashchange", handleHashChange);
    return () => window.removeEventListener("hashchange", handleHashChange);
  }, []);

  if (hash === "#/tasks") return <TaskListPage />;
  if (hash === "#/create") return <CreateTaskPage />;
  if (hash === "#/report") return <ReportPreviewPage />;
  if (hash === "#/compliance") return <ComplianceReviewPage />;
  return <WorkbenchPage />;
}
