import React from 'react';
import { CheckCircle2, AlertTriangle, ShieldCheck, Flame, Droplet, Sparkles } from 'lucide-react';

const LIQUID_META = {
  fresh_milk: { label: 'Pure Fresh Milk', emoji: '🥛', color: 'text-emerald-400', bg: 'bg-emerald-500/10' },
  adulterated_milk_10: { label: 'Adulterated Milk (10% Dilution)', emoji: '🥛', color: 'text-amber-400', bg: 'bg-amber-500/10' },
  adulterated_milk_20: { label: 'Adulterated Milk (20% Dilution)', emoji: '🥛', color: 'text-orange-400', bg: 'bg-orange-500/10' },
  adulterated_milk_30: { label: 'Adulterated Milk (30% Dilution)', emoji: '🥛', color: 'text-rose-400', bg: 'bg-rose-500/10' },
  plain_water: { label: 'Plain Drinking Water', emoji: '💧', color: 'text-sky-400', bg: 'bg-sky-500/10' },
  salt_water: { label: 'Saline Solution (Salt Water)', emoji: '🧂', color: 'text-blue-400', bg: 'bg-blue-500/10' },
  lemon_water: { label: 'Lemon Water (Citric Acid)', emoji: '🍋', color: 'text-yellow-400', bg: 'bg-yellow-500/10' },
  cola: { label: 'Cola Soft Drink', emoji: '🥤', color: 'text-red-400', bg: 'bg-red-500/10' },
  orange_juice: { label: '100% Orange Juice', emoji: '🍊', color: 'text-orange-400', bg: 'bg-orange-500/10' },
};

export default function PredictionCard({ prediction, loading }) {
  if (!prediction) {
    return (
      <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6 flex flex-col items-center justify-center text-center min-h-[340px]">
        <div className="p-3 bg-slate-800/80 rounded-full text-slate-500 mb-3 animate-pulse">
          <Droplet className="w-8 h-8" />
        </div>
        <h4 className="text-sm font-medium text-slate-300">Awaiting Sensor Acquisition</h4>
        <p className="text-xs text-slate-500 max-w-xs mt-1">
          Select a virtual liquid above or enter manual values to execute PyTorch ANN inference.
        </p>
      </div>
    );
  }

  const meta = LIQUID_META[prediction.label] || {
    label: prediction.label.replace(/_/g, ' '),
    emoji: '🧪',
    color: 'text-slate-200',
    bg: 'bg-slate-800',
  };

  const confidencePct = (prediction.confidence * 100).toFixed(1);
  const milkEst = prediction.adulteration_estimate_if_milk;

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      <div className="flex items-center justify-between border-b border-slate-800/80 pb-3">
        <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
          AI Chemosensor Classification
        </span>
        <span className="text-[11px] font-mono text-slate-400 flex items-center gap-1">
          <Sparkles className="w-3 h-3 text-purple-400" />
          PyTorch 1D-Conv ANN
        </span>
      </div>

      {/* Main Prediction Display */}
      <div className="space-y-1">
        <div className="flex items-center gap-2">
          <span className="text-2xl">{meta.emoji}</span>
          <h2 className={`text-xl font-bold tracking-tight capitalize ${meta.color}`}>
            {meta.label}
          </h2>
        </div>
        <div className="flex items-baseline gap-2 pt-1">
          <span className="text-3xl font-extrabold font-mono text-white tracking-tight">
            {confidencePct}%
          </span>
          <span className="text-xs text-slate-400 font-medium">Confidence Score</span>
        </div>
      </div>

      {/* Top-3 Probability Bars */}
      <div className="space-y-2 pt-1 border-t border-slate-800/60">
        <span className="text-xs font-medium text-slate-400 block mb-1">
          Top-3 Ranked Probabilities:
        </span>
        {prediction.top3.map((item, idx) => {
          const itemMeta = LIQUID_META[item.label] || { label: item.label.replace(/_/g, ' ') };
          const pct = (item.probability * 100).toFixed(1);
          return (
            <div key={item.label} className="space-y-1">
              <div className="flex justify-between text-xs">
                <span className="text-slate-300 font-medium">
                  {idx + 1}. {itemMeta.label}
                </span>
                <span className="font-mono text-slate-400">{pct}%</span>
              </div>
              <div className="h-2 w-full bg-slate-950 rounded-full overflow-hidden border border-slate-800">
                <div
                  className={`h-full rounded-full transition-all duration-500 ${
                    idx === 0 ? 'bg-blue-500' : idx === 1 ? 'bg-slate-500' : 'bg-slate-700'
                  }`}
                  style={{ width: `${pct}%` }}
                />
              </div>
            </div>
          );
        })}
      </div>

      {/* Milk Adulteration Alert Card (When applicable) */}
      {milkEst && (
        <div
          className={`mt-4 p-3.5 rounded-xl border flex items-start gap-3 transition-all ${
            milkEst.severity_level === 'SAFE'
              ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-300'
              : milkEst.severity_level === 'MILD_ADULTERATION'
              ? 'bg-yellow-500/10 border-yellow-500/30 text-yellow-300'
              : 'bg-rose-500/10 border-rose-500/30 text-rose-300'
          }`}
        >
          {milkEst.severity_level === 'SAFE' ? (
            <ShieldCheck className="w-5 h-5 flex-shrink-0 mt-0.5 text-emerald-400" />
          ) : (
            <AlertTriangle className="w-5 h-5 flex-shrink-0 mt-0.5 text-rose-400" />
          )}
          <div className="space-y-1">
            <div className="flex items-center justify-between gap-2">
              <h4 className="text-xs font-bold uppercase tracking-wider">
                {milkEst.adulteration_band}
              </h4>
              <span className="text-xs font-mono font-bold px-1.5 py-0.2 rounded bg-black/30">
                {milkEst.estimated_water_percentage}% Water
              </span>
            </div>
            <p className="text-[11px] opacity-90 leading-relaxed">
              {milkEst.severity_level === 'SAFE'
                ? 'Sample matches unadulterated fresh milk electrochemical profile.'
                : 'Sample shows significant ionic dilution in conductivity and TDS, indicating water tampering.'}
            </p>
          </div>
        </div>
      )}

    </div>
  );
}
