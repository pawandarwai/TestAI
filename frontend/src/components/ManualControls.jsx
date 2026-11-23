import React, { useState } from 'react';
import { Sliders, Sparkles, Wand2 } from 'lucide-react';

const PRESETS = [
  { label: 'Fresh Milk', ph: 6.65, tds: 1360.0, conductivity: 4850.0, temperature: 24.0 },
  { label: 'Adulterated Milk (20%)', ph: 6.75, tds: 1180.0, conductivity: 3800.0, temperature: 23.5 },
  { label: 'Drinking Water', ph: 7.20, tds: 190.0, conductivity: 290.0, temperature: 24.5 },
  { label: 'Saline Solution', ph: 7.05, tds: 2230.0, conductivity: 4300.0, temperature: 23.0 },
  { label: 'Orange Juice', ph: 3.80, tds: 2180.0, conductivity: 3250.0, temperature: 22.5 },
];

export default function ManualControls({ onAnalyze, loading }) {
  const [ph, setPh] = useState(6.65);
  const [tds, setTds] = useState(1360.0);
  const [conductivity, setConductivity] = useState(4850.0);
  const [temperature, setTemperature] = useState(24.0);

  const applyPreset = (preset) => {
    setPh(preset.ph);
    setTds(preset.tds);
    setConductivity(preset.conductivity);
    setTemperature(preset.temperature);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onAnalyze({
      ph: parseFloat(ph),
      tds: parseFloat(tds),
      conductivity: parseFloat(conductivity),
      temperature: parseFloat(temperature),
      source: 'simulated',
    });
  };

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800/80 pb-3">
        <div className="flex items-center gap-2">
          <Sliders className="w-5 h-5 text-purple-400" />
          <h3 className="text-sm font-semibold text-slate-100">
            Manual Sensor Parameters
          </h3>
          <span className="text-xs text-slate-400">
            (Enter custom electrode readings)
          </span>
        </div>

        {/* Quick Presets */}
        <div className="flex items-center gap-1.5 flex-wrap">
          <span className="text-xs text-slate-500 font-medium mr-1 flex items-center gap-1">
            <Wand2 className="w-3 h-3" /> Presets:
          </span>
          {PRESETS.map((p) => (
            <button
              key={p.label}
              type="button"
              onClick={() => applyPreset(p)}
              className="px-2 py-1 text-[11px] rounded bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition"
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      <form onSubmit={handleSubmit} className="grid grid-cols-2 md:grid-cols-5 gap-3.5 items-end">
        {/* pH input */}
        <div>
          <label className="block text-xs font-medium text-slate-400 mb-1">
            pH Level (0-14)
          </label>
          <input
            type="number"
            step="0.01"
            min="0"
            max="14"
            value={ph}
            onChange={(e) => setPh(e.target.value)}
            required
            className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-slate-100 font-mono focus:outline-none focus:ring-2 focus:ring-purple-500/50"
          />
        </div>

        {/* TDS input */}
        <div>
          <label className="block text-xs font-medium text-slate-400 mb-1">
            TDS (ppm / mg/L)
          </label>
          <input
            type="number"
            step="1"
            min="0"
            value={tds}
            onChange={(e) => setTds(e.target.value)}
            required
            className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-slate-100 font-mono focus:outline-none focus:ring-2 focus:ring-purple-500/50"
          />
        </div>

        {/* Conductivity input */}
        <div>
          <label className="block text-xs font-medium text-slate-400 mb-1">
            Conductivity (&mu;S/cm)
          </label>
          <input
            type="number"
            step="1"
            min="0"
            value={conductivity}
            onChange={(e) => setConductivity(e.target.value)}
            required
            className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-slate-100 font-mono focus:outline-none focus:ring-2 focus:ring-purple-500/50"
          />
        </div>

        {/* Temperature input */}
        <div>
          <label className="block text-xs font-medium text-slate-400 mb-1">
            Temperature (&deg;C)
          </label>
          <input
            type="number"
            step="0.1"
            value={temperature}
            onChange={(e) => setTemperature(e.target.value)}
            required
            className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-slate-100 font-mono focus:outline-none focus:ring-2 focus:ring-purple-500/50"
          />
        </div>

        {/* Submit Button */}
        <div className="col-span-2 md:col-span-1">
          <button
            type="submit"
            disabled={loading}
            className="w-full flex items-center justify-center gap-1.5 px-4 py-2 bg-purple-600 hover:bg-purple-500 active:scale-95 disabled:opacity-50 text-white font-medium text-sm rounded-lg shadow-md shadow-purple-600/20 transition"
          >
            <Sparkles className="w-4 h-4" />
            <span>{loading ? 'Analyzing...' : 'Analyze'}</span>
          </button>
        </div>
      </form>
    </div>
  );
}
