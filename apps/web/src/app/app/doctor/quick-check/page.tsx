"use client";

import { useState } from "react";

import { AppShell } from "@/components/layout/AppShell";
import { Button } from "@/components/ui/Button";
import { Card, CardDescription, CardTitle } from "@/components/ui/Card";
import { Input, Label } from "@/components/ui/Input";
import { useAuth } from "@/hooks/useAuth";
import { normalizeApiError } from "@/lib/errors";
import {
  quickResultCheck,
  type QuickCheckInput,
  type QuickCheckResult,
  type QuickCheckStatus,
} from "@/lib/api/quickResultCheck";

type Row = { id: number; test: string; value: string; unit: string; reference: string; previous: string; panic_low: string; panic_high: string };

const MAX_ROWS = 20;
const emptyRow = (id: number): Row => ({ id, test: "", value: "", unit: "", reference: "", previous: "", panic_low: "", panic_high: "" });

const STATUS_STYLE: Record<QuickCheckStatus, string> = {
  normal: "text-emerald-700",
  low: "text-amber-700",
  high: "text-amber-700",
  critical_low: "font-semibold text-red-700",
  critical_high: "font-semibold text-red-700",
  unknown: "text-slate-500",
};

const FIELDS: { key: keyof Omit<Row, "id">; label: string; placeholder?: string }[] = [
  { key: "test", label: "Chỉ số", placeholder: "VD: Kali" },
  { key: "value", label: "Kết quả", placeholder: "VD: 5,4" },
  { key: "unit", label: "Đơn vị", placeholder: "mmol/L" },
  { key: "reference", label: "Khoảng tham chiếu", placeholder: "3.5-5.0 hoặc <5.7" },
  { key: "previous", label: "Lần trước (nếu có)" },
  { key: "panic_low", label: "Nguy kịch thấp ≤" },
  { key: "panic_high", label: "Nguy kịch cao ≥" },
];

export default function QuickCheckPage() {
  const { accessToken, activeOrganizationId } = useAuth();
  const [rows, setRows] = useState<Row[]>([emptyRow(1)]);
  const [result, setResult] = useState<QuickCheckResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const update = (id: number, key: keyof Omit<Row, "id">, value: string) =>
    setRows((current) => current.map((r) => (r.id === id ? { ...r, [key]: value } : r)));

  const submit = async () => {
    if (!accessToken) return;
    const items: QuickCheckInput[] = rows
      .filter((r) => r.test.trim() || r.value.trim())
      .map(({ id: _id, ...r }) => {
        void _id;
        return Object.fromEntries(Object.entries(r).filter(([, v]) => v.trim() !== "")) as unknown as QuickCheckInput;
      });
    if (items.length === 0) {
      setError("Nhập ít nhất một chỉ số và kết quả.");
      return;
    }
    setBusy(true);
    setError(null);
    try {
      setResult(await quickResultCheck({ token: accessToken, organizationId: activeOrganizationId }, items));
    } catch (err) {
      setError(normalizeApiError(err));
    } finally {
      setBusy(false);
    }
  };

  return (
    <AppShell title="Soi nhanh chỉ số" workspacePath="/app/doctor">
      <Card className="mb-4">
        <CardTitle>Soi nhanh chỉ số xét nghiệm</CardTitle>
        <CardDescription>
          Nhập vài chỉ số kèm khoảng tham chiếu của lab trả kết quả. Hệ thống báo chỉ số nào thấp, cao, nguy kịch hoặc thay
          đổi đột ngột so với lần trước. Số liệu chỉ được kiểm tra tức thời, không được lưu và không gửi ra ngoài.
        </CardDescription>
        <div className="mt-4 space-y-4">
          {rows.map((row, index) => (
            <div key={row.id} className="grid gap-3 rounded-lg border border-slate-200 p-3 sm:grid-cols-4 lg:grid-cols-7">
              {FIELDS.map((f) => (
                <div key={f.key}>
                  <Label htmlFor={`${f.key}-${row.id}`}>{f.label}</Label>
                  <Input
                    id={`${f.key}-${row.id}`}
                    value={row[f.key]}
                    placeholder={f.placeholder}
                    onChange={(e) => update(row.id, f.key, e.target.value)}
                  />
                </div>
              ))}
              {rows.length > 1 ? (
                <div className="sm:col-span-4 lg:col-span-7">
                  <Button variant="ghost" onClick={() => setRows((cur) => cur.filter((r) => r.id !== row.id))}>
                    Xóa dòng {index + 1}
                  </Button>
                </div>
              ) : null}
            </div>
          ))}
        </div>
        <div className="mt-4 flex flex-wrap gap-2">
          <Button
            variant="outline"
            disabled={rows.length >= MAX_ROWS}
            onClick={() => setRows((cur) => [...cur, emptyRow(Math.max(...cur.map((r) => r.id)) + 1)])}
          >
            Thêm chỉ số
          </Button>
          <Button onClick={() => void submit()} disabled={busy}>
            {busy ? "Đang kiểm tra…" : "Kiểm tra"}
          </Button>
        </div>
        {error ? <p className="mt-3 text-sm text-red-600">{error}</p> : null}
      </Card>

      {result ? (
        <Card>
          <CardTitle>Kết quả soi nhanh</CardTitle>
          {result.attention.length > 0 ? (
            <p className="mt-2 text-sm font-medium text-amber-700">Cần chú ý: {result.attention.join(", ")}</p>
          ) : (
            <p className="mt-2 text-sm text-emerald-700">Không có chỉ số nào cần chú ý theo các giá trị đã nhập.</p>
          )}
          <ul className="mt-3 space-y-3 text-sm">
            {result.items.map((item, i) => (
              <li key={`${item.test}-${i}`} className="rounded-lg border border-slate-200 p-3">
                <p>
                  <span className="font-medium">{item.test}</span>: {String(item.value ?? "")} {item.unit}
                  {item.reference ? <span className="text-slate-500"> (tham chiếu {item.reference})</span> : null}
                </p>
                <p className={STATUS_STYLE[item.status]}>{item.label}</p>
                {item.notes.map((n) => (
                  <p key={n} className="text-slate-600">
                    {n}
                  </p>
                ))}
              </li>
            ))}
          </ul>
          <p className="mt-4 text-sm font-medium text-slate-700">Nhắc việc trước khi duyệt</p>
          <ul className="mt-1 list-disc pl-5 text-sm text-slate-600">
            {result.checklist.map((c) => (
              <li key={c}>{c}</li>
            ))}
          </ul>
          <p className="mt-4 text-xs text-slate-500">{result.disclaimer}</p>
        </Card>
      ) : null}
    </AppShell>
  );
}
