export function StatusBadge({ children, tone }: { children: string; tone: "green" | "amber" | "blue" }) {
  return <span className={`status-badge status-badge--${tone}`}>{children}</span>;
}
