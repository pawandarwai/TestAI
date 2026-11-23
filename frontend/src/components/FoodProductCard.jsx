import React from 'react';
import ScoreGauge from './ScoreGauge';
import { 
  ShieldCheck, 
  AlertTriangle, 
  AlertOctagon, 
  Flame, 
  Info, 
  CheckCircle2, 
  Scale, 
  Sparkles,
  HelpCircle
} from 'lucide-react';

export default function FoodProductCard({ product, onSelectForCompare, isComparing }) {
  if (!product) return null;

  const score = product.score || 0;
  const verdict = product.verdict || 'Eat in moderation';
  const nutriGrade = product.nutri_grade || 'C';
  const per100g = product.per_100g || {};
  const flaggedAdditives = product.flagged_additives || [];
  const reasons = product.reasons || [];

  // Verdict Badge Styling
  let verdictColor = 'bg-amber-500/15 text-amber-300 border-amber-500/30';
  let VerdictIcon = AlertTriangle;
  if (verdict === 'Safe to eat') {
    verdictColor = 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30';
    VerdictIcon = ShieldCheck;
  } else if (verdict === 'Avoid / limit') {
    verdictColor = 'bg-rose-500/15 text-rose-300 border-rose-500/30';
    VerdictIcon = AlertOctagon;
  }

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 shadow-sm space-y-5 flex flex-col justify-between">
      
      {/* Top Header */}
      <div>
        <div className="flex items-start justify-between gap-3 border-b border-slate-800/80 pb-3">
          <div>
            <div className="flex items-center gap-2 flex-wrap">
              <span className="text-xs font-mono uppercase text-slate-400 font-semibold">
                {product.brand}
              </span>
              <span className="text-slate-600">&bull;</span>
              <span className="text-xs px-2 py-0.5 rounded bg-slate-800 text-slate-300 capitalize font-medium">
                {product.category?.replace(/_/g, ' ')}
              </span>

              {/* ESTIMATED badge requirement */}
              {product.estimated && (
                <span 
                  className="px-2 py-0.5 text-[10px] uppercase font-bold rounded-full bg-blue-500/15 text-blue-400 border border-blue-500/30 flex items-center gap-1"
                  title="Nutritional values approximated from crowd-sourced catalog or standard formulations"
                >
                  <Info className="w-3 h-3" />
                  ESTIMATED
                </span>
              )}
            </div>

            <h3 className="text-lg font-bold text-slate-100 mt-1 leading-snug">
              {product.name}
            </h3>
          </div>

          {onSelectForCompare && (
            <button
              onClick={() => onSelectForCompare(product)}
              className={`flex-shrink-0 flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-lg border transition ${
                isComparing
                  ? 'bg-blue-600 text-white border-blue-500'
                  : 'bg-slate-800 hover:bg-slate-700 text-slate-300 border-slate-700'
              }`}
            >
              <Scale className="w-3.5 h-3.5" />
              <span>{isComparing ? 'Comparing' : 'Compare'}</span>
            </button>
          )}
        </div>

        {/* Score & Verdict Row */}
        <div className="grid grid-cols-1 sm:grid-cols-12 gap-4 items-center bg-slate-950/60 p-4 rounded-xl border border-slate-800/80 mt-4">
          <div className="sm:col-span-4 flex justify-center sm:justify-start">
            <ScoreGauge score={score} nutriGrade={nutriGrade} />
          </div>

          <div className="sm:col-span-8 space-y-2 text-center sm:text-left">
            <div className="flex items-center justify-center sm:justify-start gap-2">
              <span className={`inline-flex items-center gap-1.5 px-3 py-1 text-xs font-bold uppercase tracking-wider rounded-lg border ${verdictColor}`}>
                <VerdictIcon className="w-4 h-4" />
                {verdict}
              </span>
            </div>
            <p className="text-xs text-slate-400 leading-relaxed">
              {verdict === 'Safe to eat' && 'Wholesome composition with balanced nutrient profiles and no high-risk additives.'}
              {verdict === 'Eat in moderation' && 'Moderate levels of sugar, sodium, or processed saturated fats. Enjoy occasionally.'}
              {verdict === 'Avoid / limit' && 'High load of critical sugars, saturated fats, sodium, or flagged additive preservatives.'}
            </p>
          </div>
        </div>

        {/* Nutrition Table (per 100g) */}
        <div className="mt-4 space-y-2">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span className="font-semibold text-slate-300 uppercase tracking-wider text-[11px]">
              Nutritional Profile (per 100g)
            </span>
            <span className="font-mono text-slate-500">Declared Label Values</span>
          </div>

          <div className="grid grid-cols-3 sm:grid-cols-6 gap-2">
            {/* Calories */}
            <div className="p-2.5 rounded-lg bg-slate-950/80 border border-slate-800 text-center">
              <div className="text-[10px] text-slate-500 uppercase">Energy</div>
              <div className="text-sm font-bold font-mono text-slate-200 mt-0.5">
                {per100g.energy_kcal ?? 0}
              </div>
              <div className="text-[9px] text-slate-500">kcal</div>
            </div>

            {/* Sugars */}
            <div className={`p-2.5 rounded-lg bg-slate-950/80 border text-center ${
              (per100g.sugar_g || 0) > 20 ? 'border-rose-500/40 text-rose-300' : 'border-slate-800 text-slate-200'
            }`}>
              <div className="text-[10px] text-slate-500 uppercase">Sugars</div>
              <div className="text-sm font-bold font-mono mt-0.5">
                {per100g.sugar_g ?? 0}g
              </div>
              <div className="text-[9px] text-slate-500">{(per100g.sugar_g || 0) > 20 ? 'High' : 'Normal'}</div>
            </div>

            {/* Saturated Fat */}
            <div className={`p-2.5 rounded-lg bg-slate-950/80 border text-center ${
              (per100g.saturated_fat_g || 0) > 10 ? 'border-rose-500/40 text-rose-300' : 'border-slate-800 text-slate-200'
            }`}>
              <div className="text-[10px] text-slate-500 uppercase">Sat. Fat</div>
              <div className="text-sm font-bold font-mono mt-0.5">
                {per100g.saturated_fat_g ?? 0}g
              </div>
              <div className="text-[9px] text-slate-500">{(per100g.saturated_fat_g || 0) > 10 ? 'Elevated' : 'Normal'}</div>
            </div>

            {/* Sodium */}
            <div className={`p-2.5 rounded-lg bg-slate-950/80 border text-center ${
              (per100g.sodium_mg || 0) > 800 ? 'border-rose-500/40 text-rose-300' : 'border-slate-800 text-slate-200'
            }`}>
              <div className="text-[10px] text-slate-500 uppercase">Sodium</div>
              <div className="text-sm font-bold font-mono mt-0.5">
                {per100g.sodium_mg ? Math.round(per100g.sodium_mg) : 0}
              </div>
              <div className="text-[9px] text-slate-500">mg</div>
            </div>

            {/* Fibre */}
            <div className="p-2.5 rounded-lg bg-slate-950/80 border border-slate-800 text-center">
              <div className="text-[10px] text-slate-500 uppercase">Fibre</div>
              <div className="text-sm font-bold font-mono text-emerald-400 mt-0.5">
                {per100g.fibre_g ?? 0}g
              </div>
              <div className="text-[9px] text-slate-500">{(per100g.fibre_g || 0) >= 3.5 ? 'Good' : 'Low'}</div>
            </div>

            {/* Protein */}
            <div className="p-2.5 rounded-lg bg-slate-950/80 border border-slate-800 text-center">
              <div className="text-[10px] text-slate-500 uppercase">Protein</div>
              <div className="text-sm font-bold font-mono text-blue-400 mt-0.5">
                {per100g.protein_g ?? 0}g
              </div>
              <div className="text-[9px] text-slate-500">{(per100g.protein_g || 0) >= 7 ? 'Rich' : 'Standard'}</div>
            </div>
          </div>
        </div>

        {/* Flagged Additives */}
        <div className="mt-4 space-y-2">
          <span className="font-semibold text-slate-300 uppercase tracking-wider text-[11px] block">
            Additive Safety Audit ({flaggedAdditives.length} flagged)
          </span>

          {flaggedAdditives.length === 0 ? (
            <div className="p-2.5 rounded-lg bg-slate-950/60 border border-slate-800 text-xs text-emerald-400 flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 flex-shrink-0" />
              <span>No controversial or high-risk chemical additives detected.</span>
            </div>
          ) : (
            <div className="space-y-1.5">
              {flaggedAdditives.map((add, idx) => (
                <div
                  key={idx}
                  className="p-2 rounded-lg bg-slate-950 border border-slate-800/80 text-xs flex flex-col sm:flex-row sm:items-baseline justify-between gap-1"
                >
                  <div className="flex items-center gap-2">
                    <span className={`px-1.5 py-0.2 rounded text-[10px] font-bold font-mono ${
                      add.risk === 'HIGH' 
                        ? 'bg-rose-500/20 text-rose-300 border border-rose-500/30' 
                        : 'bg-amber-500/20 text-amber-300 border border-amber-500/30'
                    }`}>
                      {add.code}
                    </span>
                    <span className="font-semibold text-slate-200">{add.name}</span>
                  </div>
                  <span className="text-[11px] text-slate-400 italic">
                    {add.note}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Reasons List */}
        <div className="mt-4 space-y-2">
          <span className="font-semibold text-slate-300 uppercase tracking-wider text-[11px] block">
            Why this score? (Transparent Breakdown)
          </span>
          <ul className="space-y-1 text-xs text-slate-400">
            {reasons.map((r, idx) => (
              <li key={idx} className="flex items-start gap-2">
                <span className="text-slate-600 mt-1">&bull;</span>
                <span>{r}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>

      {/* Mandatory Disclaimer Footer */}
      <div className="pt-3 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-slate-500">
        <span className="flex items-center gap-1.5 italic">
          <Info className="w-3.5 h-3.5 text-slate-500" />
          {product.disclaimer || 'General guidance, not medical advice.'}
        </span>
        <span className="font-mono text-[10px] text-slate-600">FSSAI / Nutri-Score Core</span>
      </div>

    </div>
  );
}
