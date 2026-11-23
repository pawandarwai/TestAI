import React from 'react';
import ScoreGauge from './ScoreGauge';
import { 
  Scale, 
  ArrowRight, 
  Trophy, 
  ShieldCheck, 
  AlertTriangle, 
  AlertOctagon, 
  Check, 
  X, 
  Info,
  TrendingDown,
  TrendingUp
} from 'lucide-react';

export default function FoodComparison({ productA, productB, allProducts, onSelectA, onSelectB, onClose }) {
  if (!productA || !productB) {
    return (
      <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6 text-center text-slate-400">
        Please select two products to compare.
      </div>
    );
  }

  // Calculate winner
  const scoreDiff = (productA.score || 0) - (productB.score || 0);
  let winner = null;
  if (scoreDiff > 3) winner = productA;
  else if (scoreDiff < -3) winner = productB;

  const nutrients = [
    { key: 'energy_kcal', label: 'Energy (kcal)', unit: 'kcal', lowerIsBetter: true },
    { key: 'sugar_g', label: 'Sugars', unit: 'g', lowerIsBetter: true },
    { key: 'saturated_fat_g', label: 'Saturated Fat', unit: 'g', lowerIsBetter: true },
    { key: 'sodium_mg', label: 'Sodium', unit: 'mg', lowerIsBetter: true },
    { key: 'fibre_g', label: 'Dietary Fibre', unit: 'g', lowerIsBetter: false },
    { key: 'protein_g', label: 'Protein', unit: 'g', lowerIsBetter: false },
  ];

  return (
    <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-6 shadow-xl space-y-6">
      
      {/* Header with Product Selectors */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-slate-800 pb-4">
        <div className="flex items-center gap-2.5">
          <div className="p-2.5 rounded-xl bg-blue-500/10 border border-blue-500/20 text-blue-400">
            <Scale className="w-5 h-5" />
          </div>
          <div>
            <h2 className="text-lg font-bold text-slate-100 flex items-center gap-2">
              Head-to-Head Food Comparison
            </h2>
            <p className="text-xs text-slate-400">
              Comparing nutritional density, additive chemical load, and safety scores.
            </p>
          </div>
        </div>

        {onClose && (
          <button
            onClick={onClose}
            className="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-medium border border-slate-700 transition"
          >
            Exit Compare Mode
          </button>
        )}
      </div>

      {/* Selectors Bar */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {/* Product A Selector */}
        <div className="space-y-1">
          <label className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
            Product 1 (Left):
          </label>
          <select
            value={productA.id}
            onChange={(e) => {
              const p = allProducts.find((x) => x.id === e.target.value);
              if (p) onSelectA(p);
            }}
            className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-slate-100 font-medium focus:ring-2 focus:ring-blue-500"
          >
            {allProducts.map((p) => (
              <option key={p.id} value={p.id}>
                {p.brand} - {p.name} ({p.score} pts)
              </option>
            ))}
          </select>
        </div>

        {/* Product B Selector */}
        <div className="space-y-1">
          <label className="text-xs font-semibold text-slate-400 uppercase tracking-wider">
            Product 2 (Right):
          </label>
          <select
            value={productB.id}
            onChange={(e) => {
              const p = allProducts.find((x) => x.id === e.target.value);
              if (p) onSelectB(p);
            }}
            className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-slate-100 font-medium focus:ring-2 focus:ring-blue-500"
          >
            {allProducts.map((p) => (
              <option key={p.id} value={p.id}>
                {p.brand} - {p.name} ({p.score} pts)
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Comparison Outcome Banner */}
      <div className={`p-4 rounded-xl border flex items-center justify-between gap-4 ${
        winner 
          ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-300' 
          : 'bg-slate-800/60 border-slate-700 text-slate-300'
      }`}>
        <div className="flex items-center gap-3">
          <Trophy className={`w-6 h-6 flex-shrink-0 ${winner ? 'text-emerald-400' : 'text-slate-500'}`} />
          <div>
            <h4 className="text-sm font-bold text-white">
              {winner 
                ? `${winner.name} is the Healthier Choice (+${Math.abs(scoreDiff)} safety points)` 
                : 'Both products have comparable safety and nutritional balances.'}
            </h4>
            <p className="text-xs text-slate-300/80 mt-0.5">
              {winner === productA && `${productA.name} scores higher due to ${
                (productA.per_100g.sugar_g || 0) < (productB.per_100g.sugar_g || 0) ? 'lower sugar' : 'lower sodium / cleaner additives'
              }.`}
              {winner === productB && `${productB.name} scores higher due to ${
                (productB.per_100g.sugar_g || 0) < (productA.per_100g.sugar_g || 0) ? 'lower sugar' : 'lower sodium / cleaner additives'
              }.`}
              {!winner && 'Both options share similar nutrient profiles and processing levels.'}
            </p>
          </div>
        </div>

        <div className="text-right flex-shrink-0 font-mono text-xs">
          <span className="font-bold text-white">{productA.score}</span> vs <span className="font-bold text-white">{productB.score}</span>
        </div>
      </div>

      {/* Side-by-Side Cards Summary */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        
        {/* Product A Summary */}
        <div className="p-4 rounded-xl bg-slate-950/80 border border-slate-800 flex items-center justify-between">
          <div className="space-y-1">
            <span className="text-xs font-mono text-slate-400 uppercase">{productA.brand}</span>
            <h3 className="text-base font-bold text-white leading-snug">{productA.name}</h3>
            <span className={`inline-block text-[11px] font-bold uppercase px-2 py-0.5 rounded border ${
              productA.verdict === 'Safe to eat' ? 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30' :
              productA.verdict === 'Avoid / limit' ? 'bg-rose-500/15 text-rose-300 border-rose-500/30' :
              'bg-amber-500/15 text-amber-300 border-amber-500/30'
            }`}>
              {productA.verdict}
            </span>
          </div>
          <ScoreGauge score={productA.score} nutriGrade={productA.nutri_grade} size={90} strokeWidth={7} />
        </div>

        {/* Product B Summary */}
        <div className="p-4 rounded-xl bg-slate-950/80 border border-slate-800 flex items-center justify-between">
          <div className="space-y-1">
            <span className="text-xs font-mono text-slate-400 uppercase">{productB.brand}</span>
            <h3 className="text-base font-bold text-white leading-snug">{productB.name}</h3>
            <span className={`inline-block text-[11px] font-bold uppercase px-2 py-0.5 rounded border ${
              productB.verdict === 'Safe to eat' ? 'bg-emerald-500/15 text-emerald-300 border-emerald-500/30' :
              productB.verdict === 'Avoid / limit' ? 'bg-rose-500/15 text-rose-300 border-rose-500/30' :
              'bg-amber-500/15 text-amber-300 border-amber-500/30'
            }`}>
              {productB.verdict}
            </span>
          </div>
          <ScoreGauge score={productB.score} nutriGrade={productB.nutri_grade} size={90} strokeWidth={7} />
        </div>

      </div>

      {/* Direct Metric Differential Table */}
      <div className="overflow-x-auto rounded-xl border border-slate-800">
        <table className="w-full text-left text-xs">
          <thead className="bg-slate-950 text-slate-400 uppercase font-mono tracking-wider border-b border-slate-800">
            <tr>
              <th className="px-4 py-3">Metric (per 100g)</th>
              <th className="px-4 py-3 text-slate-200">{productA.name}</th>
              <th className="px-4 py-3 text-slate-200">{productB.name}</th>
              <th className="px-4 py-3">Difference</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/80 font-mono">
            {nutrients.map((n) => {
              const valA = productA.per_100g[n.key] ?? 0;
              const valB = productB.per_100g[n.key] ?? 0;
              const diff = valA - valB;

              let aIsBetter = false;
              let bIsBetter = false;
              if (n.lowerIsBetter) {
                if (valA < valB) aIsBetter = true;
                else if (valB < valA) bIsBetter = true;
              } else {
                if (valA > valB) aIsBetter = true;
                else if (valB > valA) bIsBetter = true;
              }

              return (
                <tr key={n.key} className="hover:bg-slate-800/30 transition">
                  <td className="px-4 py-2.5 font-sans font-medium text-slate-300">
                    {n.label}
                  </td>
                  <td className={`px-4 py-2.5 ${aIsBetter ? 'text-emerald-400 font-bold' : 'text-slate-300'}`}>
                    {valA} {n.unit}
                    {aIsBetter && <Check className="w-3.5 h-3.5 inline ml-1.5 text-emerald-400" />}
                  </td>
                  <td className={`px-4 py-2.5 ${bIsBetter ? 'text-emerald-400 font-bold' : 'text-slate-300'}`}>
                    {valB} {n.unit}
                    {bIsBetter && <Check className="w-3.5 h-3.5 inline ml-1.5 text-emerald-400" />}
                  </td>
                  <td className="px-4 py-2.5 text-slate-400">
                    {diff === 0 ? (
                      <span className="text-slate-600">Identical</span>
                    ) : (
                      <span>
                        {diff > 0 ? `+${diff.toFixed(1)}` : diff.toFixed(1)} {n.unit}
                      </span>
                    )}
                  </td>
                </tr>
              );
            })}

            {/* Additives Count Row */}
            <tr className="hover:bg-slate-800/30 transition bg-slate-950/40">
              <td className="px-4 py-2.5 font-sans font-medium text-slate-300">
                Flagged Additives
              </td>
              <td className="px-4 py-2.5">
                {(productA.flagged_additives || []).length === 0 ? (
                  <span className="text-emerald-400 font-bold">0 Flagged</span>
                ) : (
                  <span className="text-amber-400 font-bold">
                    {(productA.flagged_additives || []).length} Detected
                  </span>
                )}
              </td>
              <td className="px-4 py-2.5">
                {(productB.flagged_additives || []).length === 0 ? (
                  <span className="text-emerald-400 font-bold">0 Flagged</span>
                ) : (
                  <span className="text-amber-400 font-bold">
                    {(productB.flagged_additives || []).length} Detected
                  </span>
                )}
              </td>
              <td className="px-4 py-2.5 text-slate-400">
                {(productA.flagged_additives || []).length < (productB.flagged_additives || []).length ? (
                  <span className="text-emerald-400">{productA.name} is cleaner</span>
                ) : (productA.flagged_additives || []).length > (productB.flagged_additives || []).length ? (
                  <span className="text-emerald-400">{productB.name} is cleaner</span>
                ) : (
                  <span className="text-slate-600">Equal risk</span>
                )}
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      {/* Mandatory Disclaimer Footer */}
      <div className="pt-3 border-t border-slate-800 text-[11px] text-slate-500 flex items-center justify-between">
        <span className="flex items-center gap-1.5 italic">
          <Info className="w-3.5 h-3.5 text-slate-500" />
          General guidance, not medical advice.
        </span>
        <span className="font-mono text-[10px] text-slate-600">Comparative Nutri-Score Analysis</span>
      </div>

    </div>
  );
}
