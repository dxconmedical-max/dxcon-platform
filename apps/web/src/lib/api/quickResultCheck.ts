import { apiRequest } from "@/services/api";

export type QuickCheckInput = {
  test: string;
  value: string;
  unit?: string;
  reference?: string;
  previous?: string;
  panic_low?: string;
  panic_high?: string;
};

export type QuickCheckStatus = "normal" | "low" | "high" | "critical_low" | "critical_high" | "unknown";

export type QuickCheckItem = {
  test: string;
  value: string | number | null;
  unit: string;
  reference: string | null;
  status: QuickCheckStatus;
  label: string;
  notes: string[];
  delta?: { previous: number; change_percent: number | null; exceeded: boolean; limit_percent: number };
};

export type QuickCheckResult = {
  items: QuickCheckItem[];
  attention: string[];
  counts: Record<string, number>;
  checklist: string[];
  disclaimer: string;
};

/** Stateless: the values are checked on the server by fixed rules and are not stored. */
export async function quickResultCheck(
  ctx: { token: string; organizationId?: string | null },
  items: QuickCheckInput[],
): Promise<QuickCheckResult> {
  const response = await apiRequest<{ success: boolean; data: QuickCheckResult }>("/api/v1/quick-result-check", {
    method: "POST",
    body: { items },
    token: ctx.token,
    organizationId: ctx.organizationId ?? null,
    timeoutMs: 20_000,
  });
  return response.data;
}
