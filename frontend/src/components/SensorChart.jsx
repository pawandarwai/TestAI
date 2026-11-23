import React from 'react';
import { 
  LineChart, 
  Line, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  Legend, 
  ResponsiveContainer 
} from 'recharts';
import { Activity, Thermometer, Zap, Droplets } from 'lucide-react';

export default function SensorChart({ telemetryHistory, currentReading, isSimulated = true }) {
  const latest = currentReading || {
    ph: 7.0,
    tds: 200.0,
    conductivity: 300.0,
    temperature: 24.0,
  };

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      
      {/* Telemetry Quick Tiles */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
        {/* pH Card */}
        <div className="p-3 bg-slate-950/80 border border-slate-800/80 rounded-lg">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>pH Level</span>
            <Activity className="w-3.5 h-3.5 text-sky-400" />
          </div>
          <div className="text-xl font-bold font-mono text-sky-400 mt-1">
            {latest.ph.toFixed(2)}
          </div>
          <div className="text-[10px] text-slate-500 mt-0.5">Scale 0 - 14</div>
        </div>

        {/* TDS Card */}
        <div className="p-3 bg-slate-950/80 border border-slate-800/80 rounded-lg">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>TDS</span>
            <Droplets className="w-3.5 h-3.5 text-emerald-400" />
          </div>
          <div className="text-xl font-bold font-mono text-emerald-400 mt-1">
            {latest.tds.toFixed(1)} <span className="text-xs text-slate-400 font-sans">ppm</span>
          </div>
          <div className="text-[10px] text-slate-500 mt-0.5">Dissolved Solids</div>
        </div>

        {/* Conductivity Card */}
        <div className="p-3 bg-slate-950/80 border border-slate-800/80 rounded-lg">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>Conductivity</span>
            <Zap className="w-3.5 h-3.5 text-amber-400" />
          </div>
          <div className="text-xl font-bold font-mono text-amber-400 mt-1">
            {latest.conductivity.toFixed(1)} <span className="text-xs text-slate-400 font-sans">&mu;S/cm</span>
          </div>
          <div className="text-[10px] text-slate-500 mt-0.5">Ionic Mobility</div>
        </div>

        {/* Temperature Card */}
        <div className="p-3 bg-slate-950/80 border border-slate-800/80 rounded-lg">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>Temperature</span>
            <Thermometer className="w-3.5 h-3.5 text-rose-400" />
          </div>
          <div className="text-xl font-bold font-mono text-rose-400 mt-1">
            {latest.temperature.toFixed(1)} <span className="text-xs text-slate-400 font-sans">&deg;C</span>
          </div>
          <div className="text-[10px] text-slate-500 mt-0.5">+1.9%/&deg;C Coupling</div>
        </div>
      </div>

      {/* Real-time Line Chart */}
      <div className="pt-2">
        <div className="flex items-center justify-between mb-3">
          <div className="flex items-center gap-2">
            <h3 className="text-sm font-semibold text-slate-200">
              Live Chemosensor Dynamic Telemetry
            </h3>
            {isSimulated && (
              <span className="px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider rounded-full bg-amber-500/15 text-amber-400 border border-amber-500/30">
                SIMULATED DATA
              </span>
            )}
          </div>
          <span className="text-xs text-slate-500 font-mono">
            Time window: last {telemetryHistory.length} readings
          </span>
        </div>

        <div className="h-64 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={telemetryHistory} margin={{ top: 5, right: 25, bottom: 5, left: -10 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
              <XAxis dataKey="time" stroke="#64748b" tick={{ fontSize: 11 }} />
              
              {/* Left Axis for pH (0-14) */}
              <YAxis yAxisId="left" domain={[0, 14]} stroke="#38bdf8" tick={{ fontSize: 11 }} />
              
              {/* Right Axis for Conductivity / TDS (0 - max) */}
              <YAxis yAxisId="right" orientation="right" stroke="#fbbf24" tick={{ fontSize: 11 }} />
              
              <Tooltip
                contentStyle={{
                  backgroundColor: '#090d16',
                  borderColor: '#1e293b',
                  borderRadius: '0.5rem',
                  fontSize: '12px',
                }}
                labelStyle={{ color: '#94a3b8' }}
              />
              <Legend wrapperStyle={{ fontSize: '12px', paddingTop: '8px' }} />
              
              <Line
                yAxisId="left"
                type="monotone"
                dataKey="ph"
                name="pH (0-14)"
                stroke="#38bdf8"
                strokeWidth={2}
                dot={false}
                isAnimationActive={false}
              />
              <Line
                yAxisId="right"
                type="monotone"
                dataKey="conductivity"
                name="EC (uS/cm)"
                stroke="#fbbf24"
                strokeWidth={2}
                dot={false}
                isAnimationActive={false}
              />
              <Line
                yAxisId="right"
                type="monotone"
                dataKey="tds"
                name="TDS (ppm)"
                stroke="#4ade80"
                strokeWidth={1.5}
                strokeDasharray="4 2"
                dot={false}
                isAnimationActive={false}
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

    </div>
  );
}
