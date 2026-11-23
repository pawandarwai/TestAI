import React from 'react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Cell,
} from 'recharts';
import { HelpCircle, Layers } from 'lucide-react';

export default function ShapChart({ shapContributions, predictedLabel }) {
  if (!shapContributions) {
    return (
      <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 flex flex-col items-center justify-center text-center min-h-[220px]">
        <Layers className="w-6 h-6 text-slate-600 mb-2" />
        <span className="text-xs text-slate-500">
          Awaiting prediction to generate SHAP feature attribution.
        </span>
      </div>
    );
  }

  // Transform dictionary to array format for Recharts
  const data = Object.entries(shapContributions).map(([feature, val]) => ({
    feature: feature.toUpperCase(),
    value: parseFloat(val),
    formatted: (val > 0 ? `+${val.toFixed(4)}` : val.toFixed(4)),
  }));

  // Sort descending by absolute value
  data.sort((a, b) => Math.abs(b.value) - Math.abs(a.value));

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 shadow-sm space-y-3">
      <div className="flex items-center justify-between border-b border-slate-800/80 pb-3">
        <div className="flex items-center gap-2">
          <Layers className="w-4 h-4 text-purple-400" />
          <h3 className="text-sm font-semibold text-slate-200">
            SHAP Explainability: Why did the AI decide this?
          </h3>
        </div>
        <span className="text-[11px] font-mono text-slate-400">
          Target: {predictedLabel ? predictedLabel.replace(/_/g, ' ') : 'Sample'}
        </span>
      </div>

      <p className="text-xs text-slate-400 leading-relaxed">
        Exact SHAP contributions computed on the 1D-Conv ANN. Positive values push the network toward this classification, while negative values push away.
      </p>

      <div className="h-44 w-full pt-1">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart
            layout="vertical"
            data={data}
            margin={{ top: 5, right: 35, bottom: 5, left: 15 }}
          >
            <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" horizontal={false} />
            <XAxis type="number" stroke="#64748b" tick={{ fontSize: 11 }} />
            <YAxis
              type="category"
              dataKey="feature"
              stroke="#94a3b8"
              tick={{ fontSize: 11, fontWeight: 500 }}
              width={75}
            />
            <Tooltip
              contentStyle={{
                backgroundColor: '#090d16',
                borderColor: '#1e293b',
                borderRadius: '0.5rem',
                fontSize: '12px',
              }}
              formatter={(value) => [value.toFixed(4), 'SHAP Contribution']}
            />
            <Bar dataKey="value" radius={[0, 4, 4, 0]}>
              {data.map((entry, index) => (
                <Cell
                  key={`cell-${index}`}
                  fill={entry.value >= 0 ? '#3b82f6' : '#f43f5e'}
                />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="flex items-center justify-between text-[11px] text-slate-500 pt-2 border-t border-slate-800/60 font-mono">
        <span className="flex items-center gap-1.5">
          <span className="w-2.5 h-2.5 rounded-sm bg-blue-500 inline-block"></span>
          Positive Support
        </span>
        <span className="flex items-center gap-1.5">
          <span className="w-2.5 h-2.5 rounded-sm bg-rose-500 inline-block"></span>
          Negative Deviation
        </span>
      </div>
    </div>
  );
}
