import React, { useState, useEffect, useRef } from 'react';
import Header from './components/Header';
import SimulatorControls from './components/SimulatorControls';
import ManualControls from './components/ManualControls';
import CsvUploadControls from './components/CsvUploadControls';
import SensorChart from './components/SensorChart';
import PredictionCard from './components/PredictionCard';
import ShapChart from './components/ShapChart';
import HardwareControls from './components/HardwareControls';
import FoodCheckerPage from './components/FoodCheckerPage';
import ResultsPage from './components/ResultsPage';
import AboutPage from './components/AboutPage';
import { Cpu, CheckCircle2, Shield, Info, ExternalLink } from 'lucide-react';

const API_BASE = 'http://localhost:8000';
const WS_URL = 'ws://localhost:8000/ws/simulator';

export default function App() {
  const [activePage, setActivePage] = useState('etongue'); // 'etongue' | 'food_checker' | 'results' | 'about'
  const [activeSource, setActiveSource] = useState('simulator'); // 'simulator' | 'manual' | 'csv' | 'hardware'
  const [isHardwareConnected, setIsHardwareConnected] = useState(false);
  const [hardwareMode, setHardwareMode] = useState('none'); // 'none' | 'serial' | 'mock'

  // Simulator State
  const [selectedLiquid, setSelectedLiquid] = useState('fresh_milk');
  const [isWsConnected, setIsWsConnected] = useState(false);
  const [isPaused, setIsPaused] = useState(false);
  const [sampleCount, setSampleCount] = useState(0);

  // Telemetry & Prediction State
  const [currentReading, setCurrentReading] = useState({
    ph: 6.65,
    tds: 1360.0,
    conductivity: 4850.0,
    temperature: 24.0,
    source: 'simulated',
  });
  const [telemetryHistory, setTelemetryHistory] = useState([]);
  const [prediction, setPrediction] = useState(null);
  const [loadingPrediction, setLoadingPrediction] = useState(false);
  const [backendMetrics, setBackendMetrics] = useState(null);

  const wsRef = useRef(null);
  const isPausedRef = useRef(isPaused);
  isPausedRef.current = isPaused;
  const selectedLiquidRef = useRef(selectedLiquid);
  selectedLiquidRef.current = selectedLiquid;
  const activeSourceRef = useRef(activeSource);
  activeSourceRef.current = activeSource;
  const activePageRef = useRef(activePage);
  activePageRef.current = activePage;
  const predictionReqIdRef = useRef(0);

  // 1. Fetch Dynamic Backend Metrics on mount
  useEffect(() => {
    fetch(`${API_BASE}/api/metrics`)
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data) setBackendMetrics(data);
      })
      .catch((err) => console.log('Metrics not yet generated:', err));
  }, []);

  // 2. Perform Single Prediction (guarded against stale out-of-order responses)
  const runPrediction = async (reading, expectedSource = null) => {
    const reqId = ++predictionReqIdRef.current;
    setLoadingPrediction(true);
    try {
      const res = await fetch(`${API_BASE}/api/liquid/predict`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(reading),
      });
      if (res.ok) {
        const data = await res.json();
        if (reqId !== predictionReqIdRef.current) return;
        if (expectedSource && activeSourceRef.current !== expectedSource) return;
        setPrediction(data);
      }
    } catch (err) {
      console.error('Prediction API error:', err);
    } finally {
      if (reqId === predictionReqIdRef.current) {
        setLoadingPrediction(false);
      }
    }
  };

  // 3. WebSocket Simulator Connection
  useEffect(() => {
    if (activePage !== 'etongue' || activeSource !== 'simulator') {
      if (wsRef.current) {
        wsRef.current.onclose = null;
        wsRef.current.onmessage = null;
        wsRef.current.close();
        wsRef.current = null;
      }
      setIsWsConnected(false);
      return;
    }

    let isEffectActive = true;
    let socket = null;
    let reconnectTimer = null;

    const connectWs = () => {
      if (!isEffectActive) return;
      socket = new WebSocket(WS_URL);
      wsRef.current = socket;

      socket.onopen = () => {
        if (!isEffectActive) {
          socket.close();
          return;
        }
        setIsWsConnected(true);
        // Inform backend of latest selected liquid
        socket.send(JSON.stringify({ liquid: selectedLiquidRef.current }));
      };

      socket.onmessage = (event) => {
        if (!isEffectActive || isPausedRef.current) return;
        if (activePageRef.current !== 'etongue' || activeSourceRef.current !== 'simulator') return;
        try {
          const reading = JSON.parse(event.data);
          // Drop stale in-flight frames from previously selected liquid
          if (reading.liquid && reading.liquid !== selectedLiquidRef.current) {
            return;
          }
          setCurrentReading(reading);
          setSampleCount((prev) => prev + 1);

          const timeStr = new Date().toLocaleTimeString([], {
            minute: '2-digit',
            second: '2-digit',
          });

          setTelemetryHistory((prev) => {
            const next = [...prev, { ...reading, time: timeStr }];
            return next.slice(-25); // retain last 25 readings
          });

          // Run inference on new reading
          runPrediction(reading, 'simulator');
        } catch (e) {
          console.error('Error parsing WS frame:', e);
        }
      };

      socket.onclose = () => {
        setIsWsConnected(false);
        if (!isEffectActive) return;
        // Attempt auto reconnect after 3 seconds ONLY while still active on simulator
        reconnectTimer = setTimeout(() => {
          if (isEffectActive && activePageRef.current === 'etongue' && activeSourceRef.current === 'simulator') {
            connectWs();
          }
        }, 3000);
      };

      socket.onerror = (err) => {
        console.warn('WebSocket connection error:', err);
        if (socket) socket.close();
      };
    };

    connectWs();

    return () => {
      isEffectActive = false;
      clearTimeout(reconnectTimer);
      if (socket) {
        socket.onopen = null;
        socket.onmessage = null;
        socket.onclose = null;
        socket.onerror = null;
        socket.close();
      }
      wsRef.current = null;
    };
  }, [activePage, activeSource]);

  // Handle changing liquid in simulator
  const handleSelectLiquid = (liq) => {
    setSelectedLiquid(liq);
    selectedLiquidRef.current = liq;
    if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
      wsRef.current.send(JSON.stringify({ liquid: liq }));
    }
  };

  // Handle Manual Input Analysis
  const handleManualAnalyze = (reading) => {
    setCurrentReading(reading);
    const timeStr = new Date().toLocaleTimeString([], {
      minute: '2-digit',
      second: '2-digit',
    });
    setTelemetryHistory((prev) => {
      const next = [...prev, { ...reading, time: timeStr }];
      return next.slice(-25);
    });
    runPrediction(reading, 'manual');
  };

  // Handle CSV row inspection
  const handleInspectCsvRow = (row, rowPrediction) => {
    predictionReqIdRef.current += 1;
    const reading = {
      ph: row.ph,
      tds: row.tds,
      conductivity: row.conductivity,
      temperature: row.temperature,
      source: 'simulated',
    };
    setCurrentReading(reading);
    setPrediction(rowPrediction);
    const timeStr = new Date().toLocaleTimeString([], {
      minute: '2-digit',
      second: '2-digit',
    });
    setTelemetryHistory((prev) => [...prev, { ...reading, time: timeStr }].slice(-25));
  };

  // Handle Hardware (Web Serial or Mock Serial) input reading
  const handleHardwareReading = (reading) => {
    setCurrentReading(reading);
    const timeStr = new Date().toLocaleTimeString([], {
      minute: '2-digit',
      second: '2-digit',
    });
    setTelemetryHistory((prev) => {
      const next = [...prev, { ...reading, time: timeStr }];
      return next.slice(-25);
    });
    runPrediction(reading, 'hardware');
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col font-sans selection:bg-blue-500 selection:text-white">
      {/* Top Navbar with 4 Page Navigation Tabs */}
      <Header
        activePage={activePage}
        setActivePage={setActivePage}
        activeSource={activeSource}
        setActiveSource={setActiveSource}
        isHardwareConnected={isHardwareConnected}
      />

      {/* Main Content Area */}
      <main className="flex-1 max-w-7xl w-full mx-auto p-4 sm:p-6 lg:p-8">
        
        {/* PAGE 1: Food Checker */}
        {activePage === 'food_checker' && (
          <FoodCheckerPage />
        )}

        {/* PAGE 2: Results & Benchmarks */}
        {activePage === 'results' && (
          <ResultsPage />
        )}

        {/* PAGE 3: About & Science */}
        {activePage === 'about' && (
          <AboutPage />
        )}

        {/* PAGE 4: Electronic Tongue Dashboard */}
        {activePage === 'etongue' && (
          <div className="space-y-6">
            {/* Dynamic Controls based on selected source */}
            <section>
              {activeSource === 'simulator' && (
                <SimulatorControls
                  selectedLiquid={selectedLiquid}
                  onSelectLiquid={handleSelectLiquid}
                  isConnected={isWsConnected}
                  isPaused={isPaused}
                  onTogglePause={() => setIsPaused(!isPaused)}
                  sampleCount={sampleCount}
                />
              )}

              {activeSource === 'manual' && (
                <ManualControls onAnalyze={handleManualAnalyze} loading={loadingPrediction} />
              )}

              {activeSource === 'csv' && (
                <CsvUploadControls onSelectSampleForInspection={handleInspectCsvRow} />
              )}

              {activeSource === 'hardware' && (
                <HardwareControls
                  onHardwareReading={handleHardwareReading}
                  isHardwareConnected={isHardwareConnected}
                  setIsHardwareConnected={setIsHardwareConnected}
                  hardwareMode={hardwareMode}
                  setHardwareMode={setHardwareMode}
                />
              )}
            </section>

            {/* Dashboard Grid */}
            <section className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
              
              {/* Left Column (Line Chart & SHAP): 7 of 12 cols */}
              <div className="lg:col-span-7 space-y-6">
                <SensorChart
                  telemetryHistory={telemetryHistory}
                  currentReading={currentReading}
                  isSimulated={activeSource !== 'hardware' || !isHardwareConnected}
                />

                <ShapChart
                  shapContributions={prediction?.shap_contributions}
                  predictedLabel={prediction?.label}
                />
              </div>

              {/* Right Column (Prediction Card & Model Specs): 5 of 12 cols */}
              <div className="lg:col-span-5 space-y-6">
                <PredictionCard
                  prediction={prediction}
                  loading={loadingPrediction}
                />

                {/* Neural Network & Dynamic Validation Benchmark Card */}
                <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 shadow-sm space-y-3">
                  <div className="flex items-center justify-between border-b border-slate-800/80 pb-3">
                    <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                      Model Architecture & Benchmarks
                    </span>
                    <span className="text-[11px] font-mono text-emerald-400 flex items-center gap-1">
                      <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                      Nature 634 (2024)
                    </span>
                  </div>

                  <div className="space-y-2 text-xs">
                    <div className="flex justify-between py-1 border-b border-slate-800/40">
                      <span className="text-slate-400">Classifier:</span>
                      <span className="font-mono text-slate-200">1D-Conv ANN + k-NN Ensemble</span>
                    </div>
                    <div className="flex justify-between py-1 border-b border-slate-800/40">
                      <span className="text-slate-400">Test Accuracy (Stratified 70/30):</span>
                      <span className="font-mono font-bold text-emerald-400">
                        {backendMetrics?.stratified_70_30?.ann?.accuracy
                          ? `${(backendMetrics.stratified_70_30.ann.accuracy * 100).toFixed(2)}%`
                          : 'Loading...'}
                      </span>
                    </div>
                    <div className="flex justify-between py-1 border-b border-slate-800/40">
                      <span className="text-slate-400">Cross-Device Unseen Unit:</span>
                      <span className="font-mono font-bold text-blue-400">
                        {backendMetrics?.cross_device_unseen_unit?.ann?.accuracy
                          ? `${(backendMetrics.cross_device_unseen_unit.ann.accuracy * 100).toFixed(2)}%`
                          : 'Loading...'}
                      </span>
                    </div>
                    <div className="flex justify-between py-1 border-b border-slate-800/40">
                      <span className="text-slate-400">Normalization:</span>
                      <span className="font-mono text-slate-300">z-score (Train-fitted only)</span>
                    </div>
                    <div className="flex justify-between py-1">
                      <span className="text-slate-400">Drift & Noise Ingestion:</span>
                      <span className="font-mono text-amber-400">Coupled Thermal + Stochastic</span>
                    </div>
                  </div>

                  <div className="pt-2 text-[11px] text-slate-500 leading-relaxed border-t border-slate-800/60">
                    Pannone et al. (2024) demonstrated that deep neural architectures effectively generalize across fabrication offsets without physical hardware recalibration.
                  </div>
                </div>

              </div>

            </section>
          </div>
        )}

      </main>

      {/* Footer with Medical Disclaimer & Paper Attribution */}
      <footer className="border-t border-slate-800/80 py-4 px-6 text-center text-xs text-slate-500 flex flex-col sm:flex-row items-center justify-between max-w-7xl mx-auto w-full gap-2">
        <span>TestAI &bull; AI-Powered Electronic Tongue & Food Safety Analyzer</span>
        <span>General guidance, not medical advice &bull; Inspired by Nature 634 (2024)</span>
      </footer>
    </div>
  );
}
