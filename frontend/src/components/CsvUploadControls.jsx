import React, { useState } from 'react';
import { Upload, FileSpreadsheet, Play, CheckCircle2, AlertTriangle, Eye } from 'lucide-react';

const SAMPLE_CSV_ROWS = [
  { id: 1, ph: 6.65, tds: 1360.0, conductivity: 4850.0, temperature: 24.1, label_ref: 'fresh_milk' },
  { id: 2, ph: 6.72, tds: 1250.0, conductivity: 4350.0, temperature: 23.8, label_ref: 'adulterated_milk_10' },
  { id: 3, ph: 6.78, tds: 1180.0, conductivity: 3820.0, temperature: 23.5, label_ref: 'adulterated_milk_20' },
  { id: 4, ph: 6.88, tds: 1150.0, conductivity: 3500.0, temperature: 24.2, label_ref: 'adulterated_milk_30' },
  { id: 5, ph: 7.22, tds: 195.0, conductivity: 295.0, temperature: 24.0, label_ref: 'plain_water' },
  { id: 6, ph: 7.15, tds: 2240.0, conductivity: 4320.0, temperature: 23.2, label_ref: 'salt_water' },
  { id: 7, ph: 2.80, tds: 610.0, conductivity: 930.0, temperature: 22.0, label_ref: 'lemon_water' },
  { id: 8, ph: 2.65, tds: 730.0, conductivity: 1190.0, temperature: 23.1, label_ref: 'cola' },
  { id: 9, ph: 3.82, tds: 2190.0, conductivity: 3240.0, temperature: 22.4, label_ref: 'orange_juice' },
];

export default function CsvUploadControls({ onSelectSampleForInspection }) {
  const [batchResults, setBatchResults] = useState([]);
  const [processing, setProcessing] = useState(false);
  const [fileName, setFileName] = useState('');

  const runBatchPrediction = async (rows) => {
    setProcessing(true);
    const results = [];
    for (const row of rows) {
      try {
        const res = await fetch('http://localhost:8000/api/liquid/predict', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            ph: row.ph,
            tds: row.tds,
            conductivity: row.conductivity,
            temperature: row.temperature,
            source: 'simulated',
          }),
        });
        if (res.ok) {
          const pred = await res.json();
          results.push({ ...row, prediction: pred });
        }
      } catch (err) {
        console.error('Batch item prediction error:', err);
      }
    }
    setBatchResults(results);
    setProcessing(false);
  };

  const handleFileUpload = (e) => {
    const file = e.target.files[0];
    if (!file) return;
    setFileName(file.name);

    const reader = new FileReader();
    reader.onload = (event) => {
      const text = event.target.result;
      const lines = text.split('\n').filter((l) => l.trim().length > 0);
      const rows = [];
      const header = lines[0].toLowerCase().split(',').map((h) => h.trim());

      const phIdx = header.indexOf('ph');
      const tdsIdx = header.indexOf('tds');
      const ecIdx = header.indexOf('conductivity');
      const tempIdx = header.indexOf('temperature');

      for (let i = 1; i < lines.length; i++) {
        const cols = lines[i].split(',').map((c) => c.trim());
        if (cols.length >= 4) {
          rows.push({
            id: i,
            ph: parseFloat(cols[phIdx !== -1 ? phIdx : 0]),
            tds: parseFloat(cols[tdsIdx !== -1 ? tdsIdx : 1]),
            conductivity: parseFloat(cols[ecIdx !== -1 ? ecIdx : 2]),
            temperature: parseFloat(cols[tempIdx !== -1 ? tempIdx : 3]),
          });
        }
      }
      runBatchPrediction(rows.slice(0, 50));
    };
    reader.readAsText(file);
  };

  const handleLoadSampleBatch = () => {
    setFileName('sample_benchmarks.csv');
    runBatchPrediction(SAMPLE_CSV_ROWS);
  };

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800/80 pb-3">
        <div className="flex items-center gap-2">
          <FileSpreadsheet className="w-5 h-5 text-emerald-400" />
          <h3 className="text-sm font-semibold text-slate-100">
            Batch Sensor Dataset Prediction (CSV)
          </h3>
        </div>

        <div className="flex items-center gap-2">
          <label className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 cursor-pointer transition">
            <Upload className="w-3.5 h-3.5" />
            <span>{fileName ? `File: ${fileName}` : 'Upload CSV File'}</span>
            <input type="file" accept=".csv" onChange={handleFileUpload} className="hidden" />
          </label>

          <button
            type="button"
            onClick={handleLoadSampleBatch}
            disabled={processing}
            className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white transition disabled:opacity-50"
          >
            <Play className="w-3.5 h-3.5" />
            <span>Load & Test Benchmark Samples</span>
          </button>
        </div>
      </div>

      {processing && (
        <div className="p-4 rounded-lg bg-slate-950 border border-slate-800 text-center text-sm text-slate-400 animate-pulse">
          Running neural network inference across batch records...
        </div>
      )}

      {batchResults.length > 0 && (
        <div className="overflow-x-auto rounded-lg border border-slate-800">
          <table className="w-full text-left text-xs">
            <thead className="bg-slate-950 text-slate-400 uppercase font-mono tracking-wider border-b border-slate-800">
              <tr>
                <th className="px-3 py-2.5">Row</th>
                <th className="px-3 py-2.5">pH</th>
                <th className="px-3 py-2.5">TDS (ppm)</th>
                <th className="px-3 py-2.5">EC (&mu;S/cm)</th>
                <th className="px-3 py-2.5">Temp (&deg;C)</th>
                <th className="px-3 py-2.5">Predicted Liquid</th>
                <th className="px-3 py-2.5">Confidence</th>
                <th className="px-3 py-2.5">Adulteration</th>
                <th className="px-3 py-2.5">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60 font-mono">
              {batchResults.map((r) => {
                const pred = r.prediction;
                const isMilk = pred?.adulteration_estimate_if_milk;
                return (
                  <tr key={r.id} className="hover:bg-slate-800/40 transition">
                    <td className="px-3 py-2 text-slate-500">#{r.id}</td>
                    <td className="px-3 py-2 text-slate-200">{r.ph.toFixed(2)}</td>
                    <td className="px-3 py-2 text-slate-200">{r.tds.toFixed(1)}</td>
                    <td className="px-3 py-2 text-slate-200">{r.conductivity.toFixed(1)}</td>
                    <td className="px-3 py-2 text-slate-400">{r.temperature.toFixed(1)}</td>
                    <td className="px-3 py-2 font-semibold text-emerald-400 capitalize">
                      {pred ? pred.label.replace(/_/g, ' ') : '...'}
                    </td>
                    <td className="px-3 py-2 text-slate-300">
                      {pred ? `${(pred.confidence * 100).toFixed(1)}%` : '-'}
                    </td>
                    <td className="px-3 py-2">
                      {isMilk ? (
                        <span className="px-2 py-0.5 rounded text-[10px] uppercase font-semibold bg-amber-500/15 text-amber-300 border border-amber-500/30">
                          {isMilk.estimated_water_percentage}% Water
                        </span>
                      ) : (
                        <span className="text-slate-600 text-[11px]">N/A</span>
                      )}
                    </td>
                    <td className="px-3 py-2">
                      {pred && (
                        <button
                          onClick={() => onSelectSampleForInspection(r, pred)}
                          className="flex items-center gap-1 text-[11px] text-blue-400 hover:text-blue-300 font-sans"
                        >
                          <Eye className="w-3 h-3" /> Inspect SHAP
                        </button>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
