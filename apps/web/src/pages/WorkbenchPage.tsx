import { useEffect, useState } from "react";
import { AuditPanel } from "../components/AuditPanel";
import { Shell } from "../components/Shell";
import { StageSidebar } from "../components/StageSidebar";
import { ValuationPanel } from "../components/ValuationPanel";

export function WorkbenchPage() {
  const [toast, setToast] = useState("");

  useEffect(() => {
    function handleToast(event: Event) {
      const customEvent = event as CustomEvent<string>;
      setToast(customEvent.detail);
      window.setTimeout(() => setToast(""), 2400);
    }
    window.addEventListener("demo-toast", handleToast);
    return () => window.removeEventListener("demo-toast", handleToast);
  }, []);

  return (
    <Shell>
      <div className="workbench-grid">
        <StageSidebar />
        <ValuationPanel />
        <AuditPanel />
      </div>
      {toast && <div className="toast-message">{toast}</div>}
    </Shell>
  );
}
