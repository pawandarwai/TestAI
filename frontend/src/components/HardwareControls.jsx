import React, { useState, useEffect, useRef } from 'react';
import { 
  Cpu, 
  Usb, 
  Play, 
  Square, 
  Terminal, 
  AlertCircle, 
  CheckCircle2, 
  RefreshCw, 
  Info,
  ShieldCheck
} from 'lucide-react';

// Benchmark sample lines to replay in Mock Serial dev mode
const MOCK_SERIAL_SEQUENCES = [
  // Fresh milk baseline
  "6.65,1362.4,4855.0,24.8",
  "6.64,1359.1,4848.2,24.9",
  "6.66,1364.8,4859.3,25.0",
  "6.65,1360.0,4851.6,25.0",
  // Tampering with water (Adulterated milk transition)
  "6.71,1248.6,4320.4,24.9",
  "6.73,1242.0,4310.8,25.1",
  "6.77,1178.5,3795.0,25.0",
  "6.79,1182.0,3804.2,25.2",
  "6.84,1158.4,3525.0,25.1",
  // Rinse with plain water
  "7.22,192.5,296.0,24.7",
  "7.20,188.0,291.4,24.8",
  // Lemon water test
  "2.82,608.0,924.5,24.5",
  "2.79,602.4,918.0,24.6",
  // Saline test
  "7.12,2235.0,4310.0,24.9",
  "7.15,2241.2,4318.5,25.0",
  // Orange juice test
  "3.84,2185.0,3240.0,24.7",
  "3.86,2190.4,3245.2,24.8",
];

export default function HardwareControls({
  onHardwareReading,
  isHardwareConnected,
  setIsHardwareConnected,
  hardwareMode,
  setHardwareMode, // 'none' | 'serial' | 'mock'
}) {
  const [supported, setSupported] = useState(true);
  const [statusMessage, setStatusMessage] = useState('Ready to connect physical or mock Arduino.');
  const [errorMessage, setErrorMessage] = useState(null);
  const [serialLogs, setSerialLogs] = useState([]);
  const [baudRate, setBaudRate] = useState(9600);
  const [selectedMockPreset, setSelectedMockPreset] = useState('full_sequence');

  // References for Web Serial cleanup
  const portRef = useRef(null);
  const readerRef = useRef(null);
  const keepReadingRef = useRef(false);
  const mockTimerRef = useRef(null);
  const mockIndexRef = useRef(0);

  useEffect(() => {
    if (!('serial' in navigator)) {
      setSupported(false);
      setStatusMessage('Web Serial API is not supported in this browser. Use Chrome, Edge, or the Mock Serial dev mode.');
    }
    return () => {
      // Stop mock interval or serial reader on tab switch/unmount
      if (mockTimerRef.current) {
        clearInterval(mockTimerRef.current);
        mockTimerRef.current = null;
      }
      keepReadingRef.current = false;
      setIsHardwareConnected(false);
      setHardwareMode('none');
    };
  }, []);

  const addSerialLog = (line, type = 'data') => {
    const timestamp = new Date().toLocaleTimeString([], { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
    setSerialLogs((prev) => [...prev.slice(-40), { time: timestamp, text: line, type }]);
  };

  // ----------------------------------------------------------------------------
  // Common Line Parser: validates "pH,TDS,CONDUCTIVITY,TEMP\n"
  // ----------------------------------------------------------------------------
  const processRawLine = (rawLine) => {
    const clean = rawLine.trim();
    if (!clean) return;

    addSerialLog(clean, 'data');

    const parts = clean.split(',');
    if (parts.length < 4) {
      addSerialLog(`[Malformed Frame Ignored: expected 4 CSV tokens, got ${parts.length}]`, 'warn');
      return;
    }

    const ph = parseFloat(parts[0]);
    const tds = parseFloat(parts[1]);
    const conductivity = parseFloat(parts[2]);
    const temperature = parseFloat(parts[3]);

    if (isNaN(ph) || isNaN(tds) || isNaN(conductivity) || isNaN(temperature)) {
      addSerialLog(`[Malformed Frame: NaN numeric values detected in '${clean}']`, 'warn');
      return;
    }

    // Valid hardware reading conforming to common reading schema
    const reading = {
      ph: roundTo(ph, 2),
      tds: roundTo(tds, 1),
      conductivity: roundTo(conductivity, 1),
      temperature: roundTo(temperature, 1),
      source: 'hardware',
    };

    onHardwareReading(reading);
  };

  const roundTo = (val, dec) => parseFloat(val.toFixed(dec));

  // ----------------------------------------------------------------------------
  // Real Web Serial Implementation
  // ----------------------------------------------------------------------------
  const connectWebSerial = async () => {
    setErrorMessage(null);
    if (!('serial' in navigator)) {
      setErrorMessage('Web Serial API is not supported in this browser. Please use Chrome or Edge.');
      return;
    }

    try {
      // 1. Request user to select COM port
      const port = await navigator.serial.requestPort();
      portRef.current = port;

      // 2. Open serial connection at 9600 baud
      await port.open({ baudRate });

      setIsHardwareConnected(true);
      setHardwareMode('serial');
      setStatusMessage(`Connected to Arduino via Web Serial (${baudRate} baud).`);
      addSerialLog(`[Port Opened @ ${baudRate} baud, 8-N-1]`, 'info');

      // Listen for unexpected hardware disconnect
      port.addEventListener('disconnect', () => {
        disconnectHardware();
        addSerialLog('[Hardware Device Disconnected]', 'warn');
        setStatusMessage('Arduino disconnected.');
      });

      // 3. Continuous Line Reading Loop
      keepReadingRef.current = true;
      const textDecoder = new TextDecoderStream();
      const readableStreamClosed = port.readable.pipeTo(textDecoder.writable);
      const reader = textDecoder.readable.getReader();
      readerRef.current = reader;

      let lineBuffer = '';

      while (keepReadingRef.current) {
        const { value, done } = await reader.read();
        if (done) {
          break;
        }
        if (value) {
          lineBuffer += value;
          const lines = lineBuffer.split(/\r?\n/);
          // Keep the last partial segment in the buffer
          lineBuffer = lines.pop();

          for (const line of lines) {
            processRawLine(line);
          }
        }
      }
    } catch (err) {
      if (err.name === 'NotFoundError') {
        setStatusMessage('Port selection cancelled.');
      } else {
        console.error('Web Serial Connection Error:', err);
        setErrorMessage(err.message || 'Failed to open serial port.');
        disconnectHardware();
      }
    }
  };

  const disconnectHardware = async () => {
    keepReadingRef.current = false;

    // Cancel mock serial timer if active
    if (mockTimerRef.current) {
      clearInterval(mockTimerRef.current);
      mockTimerRef.current = null;
    }

    // Cancel Web Serial reader
    if (readerRef.current) {
      try {
        await readerRef.current.cancel();
      } catch (e) {
        // ignore
      }
      readerRef.current = null;
    }

    // Close Web Serial port
    if (portRef.current) {
      try {
        await portRef.current.close();
      } catch (e) {
        // ignore
      }
      portRef.current = null;
    }

    setIsHardwareConnected(false);
    setHardwareMode('none');
    setStatusMessage('Hardware disconnected. System returned to standby.');
    addSerialLog('[Session Terminated]', 'info');
  };

  // ----------------------------------------------------------------------------
  // Mock Serial Dev Mode (Replays CSV lines as if Arduino serial stream)
  // ----------------------------------------------------------------------------
  const startMockSerial = () => {
    disconnectHardware();
    setErrorMessage(null);
    setIsHardwareConnected(true);
    setHardwareMode('mock');
    setStatusMessage('Mock Serial Dev Mode ACTIVE (Replaying Arduino 9600-baud CSV stream at 1 Hz).');
    addSerialLog('[Mock Arduino Uno Initialized @ 9600 baud]', 'info');
    mockIndexRef.current = 0;

    mockTimerRef.current = setInterval(() => {
      const line = MOCK_SERIAL_SEQUENCES[mockIndexRef.current % MOCK_SERIAL_SEQUENCES.length];
      mockIndexRef.current += 1;
      processRawLine(line);
    }, 1000);
  };

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      
      {/* Top Banner & Status */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800/80 pb-3">
        <div className="flex items-center gap-2.5">
          <div className={`p-2 rounded-lg border ${
            isHardwareConnected 
              ? 'bg-emerald-500/10 border-emerald-500/20 text-emerald-400' 
              : 'bg-slate-800 border-slate-700 text-slate-400'
          }`}>
            <Cpu className="w-5 h-5" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h3 className="text-sm font-semibold text-slate-100">
                Hardware Interface (Web Serial & Arduino)
              </h3>
              {isHardwareConnected ? (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider rounded-full bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">
                  <CheckCircle2 className="w-3 h-3" />
                  {hardwareMode === 'mock' ? 'MOCK SERIAL CONNECTED' : 'ARDUINO LIVE'}
                </span>
              ) : (
                <span className="text-[10px] uppercase font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-400">
                  DISCONNECTED
                </span>
              )}
            </div>
            <p className="text-xs text-slate-400 mt-0.5">
              Protocol: <code className="text-slate-300">pH,TDS,CONDUCTIVITY,TEMP\n</code> at 9600 baud
            </p>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="flex items-center gap-2 flex-wrap">
          {!isHardwareConnected ? (
            <>
              {/* Real Arduino Connect Button */}
              <button
                type="button"
                onClick={connectWebSerial}
                className="flex items-center gap-1.5 px-3.5 py-2 text-xs font-semibold rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white shadow-md shadow-emerald-600/20 active:scale-95 transition"
              >
                <Usb className="w-3.5 h-3.5" />
                <span>Connect Arduino</span>
              </button>

              {/* Mock Serial Dev Mode Button */}
              <button
                type="button"
                onClick={startMockSerial}
                className="flex items-center gap-1.5 px-3.5 py-2 text-xs font-semibold rounded-lg bg-blue-600/20 hover:bg-blue-600/30 text-blue-300 border border-blue-500/30 active:scale-95 transition"
                title="Simulates live Arduino serial telemetry over Web Serial without needing physical hardware"
              >
                <Play className="w-3.5 h-3.5 text-blue-400" />
                <span>Start Mock Serial (Dev Mode)</span>
              </button>
            </>
          ) : (
            <button
              type="button"
              onClick={disconnectHardware}
              className="flex items-center gap-1.5 px-3.5 py-2 text-xs font-semibold rounded-lg bg-rose-600/20 hover:bg-rose-600/30 text-rose-300 border border-rose-500/30 active:scale-95 transition"
            >
              <Square className="w-3.5 h-3.5" />
              <span>Disconnect</span>
            </button>
          )}
        </div>
      </div>

      {/* Error Message Alert */}
      {errorMessage && (
        <div className="p-3 rounded-lg bg-rose-500/10 border border-rose-500/30 text-rose-300 text-xs flex items-center gap-2">
          <AlertCircle className="w-4 h-4 flex-shrink-0 text-rose-400" />
          <span>{errorMessage}</span>
        </div>
      )}

      {/* Hardware Info & Terminal Split Grid */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-4">
        
        {/* Hardware Status & Firmware Guide (5 cols) */}
        <div className="md:col-span-5 bg-slate-950/70 border border-slate-800 rounded-lg p-3.5 space-y-3 text-xs">
          <div className="flex items-center justify-between text-slate-300 font-medium">
            <span>Hardware Specs</span>
            <span className="font-mono text-slate-400">{baudRate} bps</span>
          </div>
          
          <div className="space-y-1.5 text-slate-400">
            <div className="flex justify-between py-1 border-b border-slate-800/60">
              <span>Firmware Sketch:</span>
              <span className="font-mono text-slate-300">arduino_etongue.ino</span>
            </div>
            <div className="flex justify-between py-1 border-b border-slate-800/60">
              <span>pH Probe Pin:</span>
              <span className="font-mono text-slate-300">Analog Pin A0</span>
            </div>
            <div className="flex justify-between py-1 border-b border-slate-800/60">
              <span>TDS Meter Pin:</span>
              <span className="font-mono text-slate-300">Analog Pin A1</span>
            </div>
            <div className="flex justify-between py-1">
              <span>Target Controller:</span>
              <span className="font-mono text-slate-300">Arduino Uno / Nano</span>
            </div>
          </div>

          <div className="p-2.5 rounded bg-slate-900 border border-slate-800/80 text-[11px] text-slate-400 leading-relaxed">
            <span className="font-semibold text-slate-200 block mb-0.5">Quick Demo Tip:</span>
            Click <strong className="text-blue-300">"Start Mock Serial"</strong> to test live hardware ingestion and watch the neural network classify fresh milk, water adulteration, and fruit juice in real-time.
          </div>
        </div>

        {/* Live Serial Stream Terminal Monitor (7 cols) */}
        <div className="md:col-span-7 bg-slate-950/90 border border-slate-800 rounded-lg p-3.5 flex flex-col font-mono text-xs">
          <div className="flex items-center justify-between text-slate-400 mb-2 border-b border-slate-800/80 pb-1.5">
            <span className="flex items-center gap-1.5 text-[11px] font-sans font-medium text-slate-300">
              <Terminal className="w-3.5 h-3.5 text-emerald-400" />
              Serial Console Monitor (COM Stream)
            </span>
            <span className="text-[10px] text-slate-500">
              {serialLogs.length} frames logged
            </span>
          </div>

          <div className="flex-1 max-h-36 overflow-y-auto space-y-1 pr-1 scrollbar-thin scrollbar-thumb-slate-800">
            {serialLogs.length === 0 ? (
              <div className="text-slate-600 text-center py-6 font-sans italic">
                Awaiting incoming serial frames from Arduino (9600 baud)...
              </div>
            ) : (
              serialLogs.map((log, idx) => (
                <div key={idx} className="flex items-start gap-2 text-[11px]">
                  <span className="text-slate-600 select-none">{log.time}</span>
                  <span className={
                    log.type === 'warn' ? 'text-rose-400' :
                    log.type === 'info' ? 'text-blue-400' :
                    'text-emerald-400 font-bold'
                  }>
                    {log.text}
                  </span>
                </div>
              ))
            )}
          </div>
        </div>

      </div>

    </div>
  );
}
