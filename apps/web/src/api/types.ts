export type StageStatus = "confirmed" | "waiting_confirmation" | "pending";

export interface StageItem {
  key: string;
  title: string;
  description: string;
  status: StageStatus;
}
