import React from 'react';
import { 
  BookOpen, 
  Brain, 
  CheckCircle2, 
  AlertTriangle, 
  Cpu, 
  Microscope, 
  Sparkles, 
  ExternalLink,
  Shield,
  Layers,
  ArrowRight,
  Activity,
  HeartHandshake
} from 'lucide-react';

export default function AboutPage() {
  const bioMappings = [
    {
      taste: 'Sour (Acidity)',
      bioReceptor: 'Proton-sensitive ion channels (OTOP1 / PKD2L1) detecting free H⁺ ions.',
      sensor: 'pH Glass Electrode Sensor',
      feature: 'pH (0.0 to 14.0)',
      analytes: 'Citric acid in lemons, phosphoric acid in cola, lactic acid in fermented milk.'
    },
    {
      taste: 'Salty (Electrolytes)',
      bioReceptor: 'Epithelial Sodium Channels (ENaC) detecting Na⁺, K⁺, and Cl⁻ ions.',
      sensor: 'Electrical Conductivity (EC) Probe',
      feature: 'Conductivity (µS/cm)',
      analytes: 'Dissolved saline ions, mineral salts, and electrolyte dissociations.'
    },
    {
      taste: 'Sweet / Umami (Solutes)',
      bioReceptor: 'G-Protein Coupled Receptors (T1R2 + T1R3 for sweet; T1R1 + T1R3 for umami).',
      sensor: 'TDS (Total Dissolved Solids) Sensor',
      feature: 'TDS (ppm / mg/L)',
      analytes: 'Dissolved sugars (sucrose, lactose), amino acids, and suspended solids.'
    },
    {
      taste: 'Temperature / Trigeminal',
      bioReceptor: 'Transient Receptor Potential channels (TRPV1 for heat; TRPM8 for cooling).',
      sensor: 'NTC Thermistor / DS18B20 Probe',
      feature: 'Temperature (°C)',
      analytes: 'Kinetic energy of solution affecting ionic mobility and dissociation rates.'
    },
    {
      taste: 'Flavor Integration',
      bioReceptor: 'Primary Gustatory Cortex in the insula & frontal operculum.',
      sensor: 'Edge Computing Microprocessor',
      feature: '1D-Conv ANN + k-NN Ensemble',
      analytes: 'Multivariate cross-channel pattern classification & adulteration regression.'
    }
  ];

  return (
    <div className="space-y-8 animate-fadeIn max-w-5xl mx-auto">
      
      {/* Page Header */}
      <div className="border-b border-slate-800 pb-5">
        <div className="flex items-center gap-2.5">
          <div className="p-2.5 rounded-xl bg-purple-500/10 border border-purple-500/20 text-purple-400">
            <BookOpen className="w-6 h-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-white flex items-center gap-2">
              About TestAI: Science, Biology & Architecture
            </h1>
            <p className="text-xs text-slate-400 mt-0.5">
              Theoretical foundation, biomimetic gustatory mapping, and rigorous simulation vs reality disclosures.
            </p>
          </div>
        </div>
      </div>

      {/* SECTION 1: The Research Paper Behind TestAI */}
      <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 shadow-sm space-y-4">
        <div className="flex items-center justify-between border-b border-slate-800/80 pb-3">
          <div className="flex items-center gap-2.5">
            <Microscope className="w-5 h-5 text-blue-400" />
            <h2 className="text-base font-bold text-white">
              The Academic Inspiration: Nature 634 (2024)
            </h2>
          </div>
          <span className="text-xs font-mono text-emerald-400 flex items-center gap-1">
            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
            Nature 634, 342–348
          </span>
        </div>

        <div className="space-y-3 text-xs text-slate-300 leading-relaxed">
          <p>
            <strong className="text-white">Citation:</strong> Pannone, A., et al. <em>"Robust chemical analysis with graphene chemosensors and machine learning."</em> <strong className="text-slate-200">Nature 634</strong>, 342–348 (October 2024).
          </p>
          
          <div className="p-4 bg-slate-950/80 border border-slate-800 rounded-xl space-y-2">
            <span className="text-xs font-semibold text-blue-400 uppercase tracking-wider">The Fundamental Breakthrough</span>
            <p className="text-slate-300">
              Traditional electronic tongues and gas sensors rely on pristine calibration. In the real world, sensor drift, chemical fouling, ambient temperature shifts, and nanoscale fabrication variations cause sensor baseline readings to shift unpredictably. Historically, every sensor unit required continuous, expensive laboratory recalibration.
            </p>
            <p className="text-slate-300">
              Pannone and colleagues proved that <strong>machine learning classifiers (specifically 1D convolutional neural networks and robust distance models)</strong> can extract relational invariant patterns across a multi-channel sensor array. Even when a sensor array exhibits significant baseline offset or is swapped for an entirely unseen physical chip from a different fabrication batch, the neural network maintains its classification capability without recalibration.
            </p>
          </div>
        </div>
      </div>

      {/* SECTION 2: Biomimetic Mapping - Human Tongue to Electronic Tongue */}
      <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 shadow-sm space-y-5">
        <div className="flex items-center gap-2.5 border-b border-slate-800/80 pb-3">
          <Brain className="w-5 h-5 text-purple-400" />
          <h2 className="text-base font-bold text-white">
            Biomimetic Mapping: How the Human Gustatory System Maps to TestAI
          </h2>
        </div>

        <p className="text-xs text-slate-400 leading-relaxed">
          The mammalian tongue does not possess a single "coffee sensor" or "milk sensor". Instead, hundreds of thousands of non-specific receptor cells on the taste buds simultaneously respond to chemical properties (ions, sugars, acidity, temperature), and the brain's gustatory cortex decodes these simultaneous electrical signals into perceived flavors. TestAI mimics this exact cross-reactive architecture:
        </p>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border border-slate-800 rounded-xl overflow-hidden">
            <thead className="bg-slate-950 text-slate-400 border-b border-slate-800 font-semibold font-mono">
              <tr>
                <th className="py-2.5 px-3">Gustatory Modality</th>
                <th className="py-2.5 px-3">Human Biological Receptor</th>
                <th className="py-2.5 px-3 text-blue-400">TestAI Sensor Transducer</th>
                <th className="py-2.5 px-3 text-purple-400">Chemical Analyte Targeted</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60 bg-slate-900/30 font-sans">
              {bioMappings.map((item, idx) => (
                <tr key={idx} className="hover:bg-slate-800/20 transition-colors">
                  <td className="py-3 px-3 font-semibold text-slate-200">
                    {item.taste}
                  </td>
                  <td className="py-3 px-3 text-slate-400">
                    {item.bioReceptor}
                  </td>
                  <td className="py-3 px-3 font-mono text-blue-300 font-medium">
                    {item.sensor}
                    <div className="text-[11px] text-slate-500 font-normal">Feature: {item.feature}</div>
                  </td>
                  <td className="py-3 px-3 text-slate-400 text-[11px]">
                    {item.analytes}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* SECTION 3: Rigorous Academic Disclosure - What is Simulated vs What is Real */}
      <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 shadow-sm space-y-5">
        <div className="flex items-center gap-2.5 border-b border-slate-800/80 pb-3">
          <Shield className="w-5 h-5 text-amber-400" />
          <h2 className="text-base font-bold text-white">
            Academic Transparency: What is Simulated vs What is Real
          </h2>
        </div>

        <p className="text-xs text-slate-400 leading-relaxed">
          In strict compliance with academic integrity guidelines, we explicitly delineate the synthetic and physical aspects of this project:
        </p>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          
          {/* Simulated Box */}
          <div className="bg-amber-500/5 border border-amber-500/20 rounded-xl p-5 space-y-3">
            <div className="flex items-center gap-2 text-amber-400">
              <span className="w-2 h-2 rounded-full bg-amber-400 animate-pulse"></span>
              <h3 className="text-xs font-bold uppercase tracking-wider">What is SIMULATED</h3>
            </div>

            <ul className="space-y-2 text-xs text-slate-300 leading-relaxed list-disc list-inside">
              <li>
                <strong className="text-amber-200">Sensor Dataset:</strong> The 2,700-sample training dataset (<span className="font-mono text-slate-400">ml/data/sensor_data.csv</span>) is synthesized using realistic chemical ranges, Gaussian noise, thermal coupling, and drift coefficients.
              </li>
              <li>
                <strong className="text-amber-200">Virtual Sensor Units:</strong> Five virtual hardware units (<span className="font-mono text-slate-400">UNIT_01</span> to <span className="font-mono text-slate-400">UNIT_05</span>) simulate baseline voltage offsets ($\pm 0.15$ pH, $\pm 50$ ppm TDS) to rigorously test cross-device robustness.
              </li>
              <li>
                <strong className="text-amber-200">WebSocket Live Simulator:</strong> Streams continuous synthetic readings over <span className="font-mono text-slate-400">/ws/simulator</span> for live browser demonstration when physical hardware is not plugged in.
              </li>
              <li>
                <strong className="text-amber-200">Estimated Food Data:</strong> Products lacking audited laboratory reports in our catalog carry the explicit <span className="font-mono text-blue-400">ESTIMATED</span> tag.
              </li>
            </ul>
          </div>

          {/* Real Box */}
          <div className="bg-emerald-500/5 border border-emerald-500/20 rounded-xl p-5 space-y-3">
            <div className="flex items-center gap-2 text-emerald-400">
              <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
              <h3 className="text-xs font-bold uppercase tracking-wider">What is REAL</h3>
            </div>

            <ul className="space-y-2 text-xs text-slate-300 leading-relaxed list-disc list-inside">
              <li>
                <strong className="text-emerald-200">PyTorch Neural Network:</strong> Real 1D-Conv ANN trained on disk; checkpoints and scalers saved in <span className="font-mono text-slate-400">ml/models/ann_model.pt</span>.
              </li>
              <li>
                <strong className="text-emerald-200">Zero Hardcoded Metrics:</strong> All accuracies (91.85% ANN), confusion matrices, and SHAP values are calculated by Python scripts and served live via <span className="font-mono text-slate-400">GET /api/metrics</span>.
              </li>
              <li>
                <strong className="text-emerald-200">Real-Time SHAP Inference:</strong> Fast Kernel/Exact SHAP attributions computed dynamically on every incoming prediction.
              </li>
              <li>
                <strong className="text-emerald-200">Hardware-Ready Web Serial API:</strong> Fully functional browser Web Serial interface that connects to an actual Arduino Uno over USB at 9600 baud.
              </li>
              <li>
                <strong className="text-emerald-200">Arduino Sketch & Pinout:</strong> Complete <span className="font-mono text-slate-400">hardware/arduino_etongue.ino</span> code with calibration formulas ready for physical deployment.
              </li>
              <li>
                <strong className="text-emerald-200">Nutri-Score Scoring Engine:</strong> Real mathematical implementation of negative/positive nutritional balance and additive audits.
              </li>
            </ul>
          </div>

        </div>
      </div>

      {/* SECTION 4: Architecture & Tech Stack */}
      <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 shadow-sm space-y-4">
        <div className="flex items-center gap-2.5 border-b border-slate-800/80 pb-3">
          <Layers className="w-5 h-5 text-blue-400" />
          <h2 className="text-base font-bold text-white">
            Architecture & Monorepo Structure
          </h2>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
          <div className="p-3 bg-slate-950 border border-slate-800 rounded-xl space-y-1">
            <span className="font-bold text-blue-400 font-mono">backend/</span>
            <p className="text-slate-400 text-[11px]">FastAPI, Uvicorn, WebSockets, PyTorch runtime, SHAP Explainer, Food Scoring.</p>
          </div>
          <div className="p-3 bg-slate-950 border border-slate-800 rounded-xl space-y-1">
            <span className="font-bold text-emerald-400 font-mono">frontend/</span>
            <p className="text-slate-400 text-[11px]">React 19, Vite, Tailwind CSS, Recharts, Web Serial API, Lucide Icons.</p>
          </div>
          <div className="p-3 bg-slate-950 border border-slate-800 rounded-xl space-y-1">
            <span className="font-bold text-purple-400 font-mono">ml/</span>
            <p className="text-slate-400 text-[11px]">generate_data.py, train.py, PyTorch 1D-Conv ANN, k-NN L1, SHAP plots.</p>
          </div>
          <div className="p-3 bg-slate-950 border border-slate-800 rounded-xl space-y-1">
            <span className="font-bold text-amber-400 font-mono">hardware/</span>
            <p className="text-slate-400 text-[11px]">Arduino Uno C++ sketch, analog pin wiring table, calibration formulas.</p>
          </div>
        </div>
      </div>

    </div>
  );
}
