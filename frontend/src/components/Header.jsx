import React from 'react';
import { 
  Activity, 
  Radio, 
  Sliders, 
  FileSpreadsheet, 
  Cpu, 
  FlaskConical, 
  Apple, 
  BarChart3, 
  BookOpen, 
  Sparkles,
  ShieldCheck
} from 'lucide-react';

export default function Header({ 
  activePage = 'etongue', 
  setActivePage, 
  activeSource, 
  setActiveSource, 
  isHardwareConnected 
}) {
  const sources = [
    { id: 'simulator', label: 'Simulator', icon: Radio },
    { id: 'manual', label: 'Manual Input', icon: Sliders },
    { id: 'csv', label: 'CSV Upload', icon: FileSpreadsheet },
    { id: 'hardware', label: 'Hardware (Serial)', icon: Cpu },
  ];

  const navPages = [
    { id: 'etongue', label: 'Electronic Tongue', icon: FlaskConical },
    { id: 'food_checker', label: 'Food Checker', icon: Apple },
    { id: 'results', label: 'Results & Benchmarks', icon: BarChart3 },
    { id: 'about', label: 'About & Science', icon: BookOpen },
  ];

  return (
    <header className="border-b border-slate-800 bg-slate-900/90 backdrop-blur sticky top-0 z-50 px-4 lg:px-8 py-3 transition-all shadow-lg">
      <div className="max-w-7xl mx-auto flex flex-col md:flex-row md:items-center md:justify-between gap-3">
        
        {/* Brand & Project Identity */}
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="p-2.5 bg-emerald-500/10 border border-emerald-500/20 rounded-xl text-emerald-400 shadow-sm shadow-emerald-500/10">
              <Activity className="w-5 h-5 animate-pulse" />
            </div>
            <div>
              <div className="flex items-center gap-2">
                <h1 className="text-xl font-bold tracking-tight text-white flex items-center gap-1.5">
                  TestAI
                </h1>
                <span className="text-[10px] font-mono px-1.5 py-0.5 rounded bg-slate-800 text-slate-400 border border-slate-700/60 font-semibold">
                  v2.0
                </span>
              </div>
              <p className="text-xs text-slate-400 hidden sm:block">
                AI Electronic Tongue & Food Safety Analyzer &bull; Nature 634 (2024)
              </p>
            </div>
          </div>

          {/* Mobile Page Switcher */}
          <div className="flex md:hidden items-center gap-1 bg-slate-950 p-1 rounded-lg border border-slate-800 overflow-x-auto">
            {navPages.map((page) => (
              <button
                key={page.id}
                onClick={() => setActivePage(page.id)}
                className={`px-2 py-1 text-[11px] font-medium rounded-md whitespace-nowrap transition-all ${
                  activePage === page.id
                    ? 'bg-blue-600 text-white shadow'
                    : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                {page.label.split(' ')[0]}
              </button>
            ))}
          </div>
        </div>

        {/* Center: Main Module Navigation Tabs (Desktop) */}
        <div className="hidden md:flex items-center gap-1 p-1 bg-slate-950/80 border border-slate-800 rounded-xl shadow-inner">
          {navPages.map((page) => {
            const Icon = page.icon;
            const isActive = activePage === page.id;

            return (
              <button
                key={page.id}
                onClick={() => setActivePage(page.id)}
                className={`flex items-center gap-2 px-3 py-1.5 text-xs font-medium rounded-lg transition-all ${
                  isActive
                    ? 'bg-blue-600 text-white shadow-md shadow-blue-500/20 font-semibold'
                    : 'text-slate-400 hover:text-slate-200 hover:bg-slate-900/60'
                }`}
              >
                <Icon className={`w-3.5 h-3.5 ${isActive ? 'text-white' : 'text-slate-400'}`} />
                <span>{page.label}</span>
              </button>
            );
          })}
        </div>

        {/* Right Section: Context-sensitive status badge & controls */}
        <div className="flex items-center gap-3">
          {activePage === 'etongue' && (
            <>
              {/* Persistent SIMULATED DATA badge rule: shown whenever source is not hardware */}
              {(!isHardwareConnected || activeSource !== 'hardware') ? (
                <span className="inline-flex items-center gap-1 px-2.5 py-1 text-xs font-semibold uppercase tracking-wider rounded-lg bg-amber-500/15 text-amber-400 border border-amber-500/30 animate-pulse whitespace-nowrap">
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-400"></span>
                  SIMULATED DATA
                </span>
              ) : (
                <span className="inline-flex items-center gap-1 px-2.5 py-1 text-xs font-semibold uppercase tracking-wider rounded-lg bg-emerald-500/15 text-emerald-400 border border-emerald-500/30 whitespace-nowrap">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400"></span>
                  HARDWARE ACTIVE
                </span>
              )}

              {/* Input Source Selector for E-Tongue */}
              <div className="flex items-center gap-1 p-1 bg-slate-950/80 border border-slate-800 rounded-xl overflow-x-auto shadow-inner">
                {sources.map((src) => {
                  const Icon = src.icon;
                  const isActive = activeSource === src.id;

                  return (
                    <button
                      key={src.id}
                      onClick={() => setActiveSource(src.id)}
                      className={`flex items-center gap-1 px-2.5 py-1 text-xs font-medium rounded-lg transition-all ${
                        isActive
                          ? 'bg-blue-600 text-white shadow-md shadow-blue-500/20 font-semibold'
                          : 'text-slate-400 hover:text-slate-200 hover:bg-slate-900/60'
                      }`}
                    >
                      <Icon className={`w-3.5 h-3.5 ${isActive ? 'text-white' : 'text-slate-400'}`} />
                      <span className="hidden sm:inline">{src.label}</span>
                    </button>
                  );
                })}
              </div>
            </>
          )}

          {activePage === 'food_checker' && (
            <div className="flex items-center gap-2">
              <span className="inline-flex items-center gap-1.5 px-3 py-1 text-xs font-medium rounded-lg bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                <Sparkles className="w-3.5 h-3.5" />
                <span>Nutri-Score Scoring Engine</span>
              </span>
            </div>
          )}

          {activePage === 'results' && (
            <div className="flex items-center gap-2">
              <span className="inline-flex items-center gap-1.5 px-3 py-1 text-xs font-medium rounded-lg bg-blue-500/10 text-blue-400 border border-blue-500/20">
                <BarChart3 className="w-3.5 h-3.5" />
                <span>Dynamic Metrics (/api/metrics)</span>
              </span>
            </div>
          )}

          {activePage === 'about' && (
            <div className="flex items-center gap-2">
              <span className="inline-flex items-center gap-1.5 px-3 py-1 text-xs font-medium rounded-lg bg-purple-500/10 text-purple-400 border border-purple-500/20">
                <BookOpen className="w-3.5 h-3.5" />
                <span>Nature 634 (2024)</span>
              </span>
            </div>
          )}
        </div>

      </div>
    </header>
  );
}
