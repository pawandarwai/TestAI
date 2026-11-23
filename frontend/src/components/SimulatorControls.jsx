import React from 'react';
import { Droplet, Play, Pause, RefreshCw, Wifi, WifiOff } from 'lucide-react';

const LIQUIDS = [
  { id: 'fresh_milk', label: '🥛 Pure Fresh Bovine Milk', category: 'Dairy' },
  { id: 'adulterated_milk_10', label: '🥛 Adulterated Milk (10% Water Added)', category: 'Adulteration' },
  { id: 'adulterated_milk_20', label: '🥛 Adulterated Milk (20% Water Added)', category: 'Adulteration' },
  { id: 'adulterated_milk_30', label: '🥛 Adulterated Milk (30% Water Added)', category: 'Adulteration' },
  { id: 'plain_water', label: '💧 Plain Drinking / Tap Water', category: 'Water' },
  { id: 'salt_water', label: '🧂 Saline Solution (Salt Water)', category: 'Saline' },
  { id: 'lemon_water', label: '🍋 Lemon Water (Diluted Citric Acid)', category: 'Acidic' },
  { id: 'cola', label: '🥤 Cola Soft Drink (Phosphoric/Carbonic)', category: 'Beverage' },
  { id: 'orange_juice', label: '🍊 100% Orange Juice (Potassium/Citric)', category: 'Beverage' },
];

export default function SimulatorControls({
  selectedLiquid,
  onSelectLiquid,
  isConnected,
  isPaused,
  onTogglePause,
  sampleCount,
}) {
  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-4 shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
      
      {/* Liquid Selector */}
      <div className="flex items-center gap-3 flex-1">
        <div className="p-2 rounded-lg bg-blue-500/10 border border-blue-500/20 text-blue-400 flex-shrink-0">
          <Droplet className="w-5 h-5" />
        </div>
        <div className="flex-1 max-w-md">
          <label className="block text-xs font-medium text-slate-400 mb-1">
            Virtual Test Solution ("Dip Sensor"):
          </label>
          <select
            value={selectedLiquid}
            onChange={(e) => onSelectLiquid(e.target.value)}
            className="w-full bg-slate-950 border border-slate-700/80 rounded-lg px-3 py-1.5 text-sm text-slate-100 font-medium focus:outline-none focus:ring-2 focus:ring-blue-500/50"
          >
            {LIQUIDS.map((liq) => (
              <option key={liq.id} value={liq.id}>
                {liq.label}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Stream Controls & Telemetry Stats */}
      <div className="flex items-center gap-3">
        {/* Connection Status Pill */}
        <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-slate-950/80 border border-slate-800 text-xs">
          {isConnected ? (
            <>
              <Wifi className="w-3.5 h-3.5 text-emerald-400 animate-pulse" />
              <span className="text-emerald-400 font-medium">WS Live (1 Hz)</span>
            </>
          ) : (
            <>
              <WifiOff className="w-3.5 h-3.5 text-rose-400" />
              <span className="text-rose-400 font-medium">Connecting...</span>
            </>
          )}
          <span className="text-slate-600">|</span>
          <span className="text-slate-400 font-mono">#{sampleCount}</span>
        </div>

        {/* Pause/Resume Stream */}
        <button
          onClick={onTogglePause}
          className={`flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-lg border transition ${
            isPaused
              ? 'bg-emerald-600/20 text-emerald-300 border-emerald-500/30 hover:bg-emerald-600/30'
              : 'bg-slate-800 hover:bg-slate-700 text-slate-300 border-slate-700'
          }`}
        >
          {isPaused ? (
            <>
              <Play className="w-3.5 h-3.5 text-emerald-400" />
              <span>Resume</span>
            </>
          ) : (
            <>
              <Pause className="w-3.5 h-3.5 text-amber-400" />
              <span>Pause</span>
            </>
          )}
        </button>
      </div>

    </div>
  );
}
