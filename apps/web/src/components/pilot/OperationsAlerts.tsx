"use client";

import { useCallback, useEffect, useState } from "react";

import { Button } from "@/components/ui/Button";
import { Card, CardDescription, CardTitle } from "@/components/ui/Card";
import { fetchEarlyWarnings, type EarlyWarnings } from "@/lib/api/opsBoard";
import { normalizeApiError } from "@/lib/errors";
import { useAuthStore } from "@/stores/authStore";

const TREND_LABEL = { up: "đang tăng", down: "đang giảm", flat: "ổn định" } as const;
const MAX_SHOWN = 10;

export function OperationsAlerts() {
  const token = useAuthStore((s) => s.accessToken);
  const organizationId = useAuthStore((s) => s.activeOrganizationId);
  const [data, setData] = useState<EarlyWarnings | null>(null);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    if (!token) return;
    try {
      setData(await fetchEarlyWarnings({ token, organizationId }));
      setError(null);
    } catch (err) {
      setError(normalizeApiError(err));
    }
  }, [token, organizationId]);

  useEffect(() => {
    void load();
  }, [load]);

  const alerts = data?.alerts ?? [];
  const forecast = data?.forecast;
  return (
    <Card className="mb-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <CardTitle>Cảnh báo vận hành</CardTitle>
          <CardDescription>
            Mẫu bị trễ, công nợ lab quá hạn, thùng lạnh sai nhiệt độ hoặc yếu pin. Tính tự động từ số liệu nội bộ.
          </CardDescription>
        </div>
        <Button variant="outline" onClick={() => void load()}>
          Làm mới
        </Button>
      </div>
      {error ? <p className="mt-3 text-sm text-red-600">{error}</p> : null}
      {data ? (
        <>
          <p className="mt-3 text-sm text-slate-700">
            <span className="font-semibold text-red-600">{data.summary.critical} nghiêm trọng</span>
            {" · "}
            <span className="font-semibold text-amber-600">{data.summary.warning} cần chú ý</span>
          </p>
          {alerts.length === 0 ? <p className="mt-2 text-sm text-slate-500">Hiện không có cảnh báo nào.</p> : null}
          <ul className="mt-2 space-y-1 text-sm">
            {alerts.slice(0, MAX_SHOWN).map((a, i) => (
              <li key={`${a.type}-${i}`} className={a.severity === "critical" ? "text-red-700" : "text-amber-700"}>
                {a.message}
              </li>
            ))}
          </ul>
          {alerts.length > MAX_SHOWN ? (
            <p className="mt-1 text-xs text-slate-500">Còn {alerts.length - MAX_SHOWN} cảnh báo khác.</p>
          ) : null}
          {forecast ? (
            <p className="mt-3 text-sm text-slate-600">
              {forecast.enough_data && forecast.expected_per_day !== undefined && forecast.trend
                ? `Dự báo: khoảng ${forecast.expected_per_day} đơn/ngày (${TREND_LABEL[forecast.trend]}). ${forecast.note}`
                : forecast.note}
            </p>
          ) : null}
        </>
      ) : null}
    </Card>
  );
}
