import React from 'react';

export default function ScoreGauge({ score = 0, nutriGrade = 'C', size = 110, strokeWidth = 8 }) {
  const radius = (size - strokeWidth) / 2;
  const circumference = 2 * Math.PI * radius;
  const safeScore = Math.max(0, Math.min(100, score || 0));
  const strokeDashoffset = circumference - (safeScore / 100) * circumference;

  // Determine color theme based on score thresholds
  let strokeColor = '#f59e0b'; // amber
  let textColor = 'text-amber-400';
  let bgColor = 'bg-amber-500/10';
  let gradeBadgeColor = 'bg-amber-500 text-slate-950';

  if (safeScore >= 65) {
    strokeColor = '#10b981'; // emerald green
    textColor = 'text-emerald-400';
    bgColor = 'bg-emerald-500/10';
    gradeBadgeColor = 'bg-emerald-500 text-slate-950';
  } else if (safeScore < 42) {
    strokeColor = '#f43f5e'; // rose red
    textColor = 'text-rose-400';
    bgColor = 'bg-rose-500/10';
    gradeBadgeColor = 'bg-rose-500 text-white';
  }

  return (
    <div className="relative inline-flex flex-col items-center justify-center">
      <svg width={size} height={size} className="rotate-[-90deg]">
        {/* Background track circle */}
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          stroke="#1e293b"
          strokeWidth={strokeWidth}
          fill="transparent"
        />
        {/* Animated Progress circle */}
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          stroke={strokeColor}
          strokeWidth={strokeWidth}
          strokeDasharray={circumference}
          strokeDashoffset={strokeDashoffset}
          strokeLinecap="round"
          fill="transparent"
          className="transition-all duration-700 ease-out"
        />
      </svg>

      {/* Center Score & Grade Text */}
      <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
        <span className={`text-2xl font-extrabold font-mono tracking-tight ${textColor}`}>
          {safeScore}
        </span>
        <span className="text-[10px] uppercase font-bold text-slate-400">/ 100</span>
      </div>

      {/* Floating Nutri-Grade Badge */}
      <div className={`absolute -bottom-1 px-2 py-0.2 rounded-full text-[10px] font-black uppercase tracking-wider shadow ${gradeBadgeColor}`}>
        Grade {nutriGrade || 'C'}
      </div>
    </div>
  );
}
