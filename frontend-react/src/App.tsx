import { useState, useEffect, useCallback, useRef } from "react";
import {
  type SensorData,
  type PredictionResult,
  FEATURES,
} from "./config";
import { loadModel, predict, isModelLoaded } from "./inference";
import { getRepairAdvice } from "./aiMechanic";
import { downloadPDFReport } from "./exportUtils";
import { predictRUL } from './rulInference';
import CarViewer, { getAnomalyKey } from './car3d/CarViewer';

const DEFAULT_NORMAL: SensorData = {
  engine_rpm: 1500,
  coolant_temp: 90,
  battery_voltage: 13.2,
  fuel_pressure: 55,
  intake_air_temp: 35,
  o2_sensor_voltage: 0.5,
  throttle_position: 25,
  speed: 60,
};

const ANOMALY_TEST: SensorData = {
  engine_rpm: 4500,
  coolant_temp: 120,
  battery_voltage: 10.8,
  fuel_pressure: 55,
  intake_air_temp: 35,
  o2_sensor_voltage: 0.5,
  throttle_position: 25,
  speed: 60,
};

const FEATURE_LABELS: Record<string, string> = {
  engine_rpm: "Engine RPM",
  coolant_temp: "Coolant Temp (°C)",
  battery_voltage: "Battery Voltage (V)",
  fuel_pressure: "Fuel Pressure (PSI)",
  intake_air_temp: "Intake Air Temp (°C)",
  o2_sensor_voltage: "O2 Sensor (V)",
  throttle_position: "Throttle Position (%)",
  speed: "Speed (km/h)",
};

const FEATURE_STEPS: Record<string, string> = {
  engine_rpm: "10",
  coolant_temp: "1",
  battery_voltage: "0.1",
  fuel_pressure: "1",
  intake_air_temp: "1",
  o2_sensor_voltage: "0.05",
  throttle_position: "1",
  speed: "5",
};

const formatSensorValue = (value: number): string => Number(value).toFixed(2);

export default function App() {
  const [sensorData, setSensorData] = useState<SensorData>({
    ...DEFAULT_NORMAL,
  });
  const [result, setResult] = useState<PredictionResult | null>(null);
  const [rulValue, setRulValue] = useState<number | null>(null);
  const [loading, setLoading] = useState(true);
  const [predicting, setPredicting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [mechanicAdvice, setMechanicAdvice] = useState<string | null>(null);
  const [isAskingAI, setIsAskingAI] = useState(false);
  const [isSimulating, setIsSimulating] = useState(false);
  const [isMuted, setIsMuted] = useState(false);
  const predictionInFlightRef = useRef(false);
  const lastSpokenAnomalyRef = useRef<string | null>(null);

  useEffect(() => {
    loadModel()
      .then(() => setLoading(false))
      .catch((err) => {
        setError(`Failed to load AI model: ${err.message}`);
        setLoading(false);
      });
  }, []);

  const handleInputChange = useCallback(
    (feature: keyof SensorData, value: string) => {
      const parsedValue = value === "" ? 0 : parseFloat(value) || 0;
      setSensorData((prev) => ({
        ...prev,
        [feature]: Number(parsedValue.toFixed(2)),
      }));
    },
    []
  );

  const fillNormal = useCallback(() => {
    setSensorData({ ...DEFAULT_NORMAL });
  }, []);

  const fillAnomaly = useCallback(() => {
    setSensorData({ ...ANOMALY_TEST });
  }, []);

  const generateSimulatedData = useCallback((baseData: SensorData): SensorData => {
    const nextData: SensorData = {
      engine_rpm: Number(Math.max(800, Math.min(5500, baseData.engine_rpm + (Math.random() - 0.5) * 250)).toFixed(2)),
      coolant_temp: Number(Math.max(70, Math.min(125, baseData.coolant_temp + (Math.random() - 0.5) * 6)).toFixed(2)),
      battery_voltage: Number(Math.max(9.5, Math.min(14.6, baseData.battery_voltage + (Math.random() - 0.5) * 0.25)).toFixed(2)),
      fuel_pressure: Number(Math.max(20, Math.min(80, baseData.fuel_pressure + (Math.random() - 0.5) * 6)).toFixed(2)),
      intake_air_temp: Number(Math.max(20, Math.min(120, baseData.intake_air_temp + (Math.random() - 0.5) * 5)).toFixed(2)),
      o2_sensor_voltage: Number(Math.max(0.1, Math.min(1.2, baseData.o2_sensor_voltage + (Math.random() - 0.5) * 0.08)).toFixed(2)),
      throttle_position: Number(Math.max(5, Math.min(100, baseData.throttle_position + (Math.random() - 0.5) * 4)).toFixed(2)),
      speed: Number(Math.max(0, Math.min(160, baseData.speed + (Math.random() - 0.5) * 8)).toFixed(2)),
    };

    if (Math.random() < 0.1) {
      const spikeType = Math.floor(Math.random() * 3);
      if (spikeType === 0) {
        nextData.engine_rpm = 4500;
      } else if (spikeType === 1) {
        nextData.coolant_temp = 118;
      } else {
        nextData.battery_voltage = 9.6;
      }
    }

    return nextData;
  }, []);

  const runPrediction = useCallback(async (overrideData: SensorData | null = null) => {
    const activeData = overrideData ?? sensorData;

    if (!isModelLoaded()) {
      setError("Model not loaded yet. Please wait.");
      return;
    }

    if (predictionInFlightRef.current) {
      return;
    }

    predictionInFlightRef.current = true;
    setPredicting(true);
    setError(null);

    try {
      const predictionResult = await predict(activeData);

      const isCatastrophic =
        activeData.engine_rpm > 5000 ||
        activeData.coolant_temp > 120 ||
        activeData.battery_voltage < 10 ||
        activeData.fuel_pressure < 20;

      // Only apply catastrophic override if the model also detected an anomaly.
      // If the model says Normal, trust it — don't let raw sensor thresholds
      // clobber the health score and severity.
      if (isCatastrophic && predictionResult.is_anomaly) {
        predictionResult.health_score = Math.min(predictionResult.health_score, 8);
        predictionResult.analysis.severity = "critical";
      }

      if (
        predictionResult.is_anomaly &&
        predictionResult.analysis.severity === "critical" &&
        !isMuted &&
        typeof window !== "undefined" &&
        typeof window.speechSynthesis !== "undefined"
      ) {
        const anomalyKey = `${predictionResult.analysis.component}:${predictionResult.label_name}`;
        if (lastSpokenAnomalyRef.current !== anomalyKey) {
          window.speechSynthesis.cancel();
          const utterance = new SpeechSynthesisUtterance(
            `Critical Alert! ${predictionResult.analysis.component} failure detected.`
          );
          utterance.rate = 1.1;
          utterance.pitch = 1.05;
          window.speechSynthesis.speak(utterance);
          lastSpokenAnomalyRef.current = anomalyKey;
        }
      }

      setResult(predictionResult);

      // Clear stale mechanic advice when running a new prediction,
      // preventing old repair advice from persisting across runs.
      setMechanicAdvice(null);

      const rulScore = await predictRUL(
        activeData,
        predictionResult.health_score,
        predictionResult.analysis.severity
      );

      setRulValue(rulScore);
    } catch (err: unknown) {
      const message =
        err instanceof Error ? err.message : "Prediction failed";

      if (message.toLowerCase().includes("session")) {
        console.warn("Skipping transient session warning during live simulation.");
      } else {
        setError(message);
      }
    } finally {
      predictionInFlightRef.current = false;
      setPredicting(false);
    }
  }, [sensorData]);

  const handleAskMechanic = useCallback(async () => {
    if (!result) return;
    setIsAskingAI(true);
    setMechanicAdvice(null);
    try {
      const advice = await getRepairAdvice(sensorData, result);
      setMechanicAdvice(advice);
    } catch (err: unknown) {
      const message = err instanceof Error ? err.message : String(err);
      setMechanicAdvice(`Failed to get advice: ${message}`);
    } finally {
      setIsAskingAI(false);
    }
  }, [sensorData, result]);

  const handleDownloadPDF = useCallback(() => {
    if (!result) return;
    // Pass rulValue to the PDF exporter
    downloadPDFReport(sensorData, result, mechanicAdvice ?? "", rulValue);
  }, [mechanicAdvice, result, sensorData, rulValue]);

  useEffect(() => {
    if (isModelLoaded() && !loading && !isSimulating) {
      const timer = setTimeout(() => runPrediction(), 300);
      return () => clearTimeout(timer);
    }
  }, [sensorData, loading, runPrediction, isSimulating]);

  useEffect(() => {
    if (!isSimulating || !isModelLoaded() || loading) {
      return;
    }

    const intervalId = window.setInterval(() => {
      setSensorData((prev) => {
        const nextData = generateSimulatedData(prev);
        void runPrediction(nextData);
        return nextData;
      });
    }, 3000);

    return () => window.clearInterval(intervalId);
  }, [generateSimulatedData, isSimulating, loading, runPrediction]);

  const healthColor =
    result && result.health_score >= 80
      ? "#22c55e"
      : result && result.health_score >= 50
        ? "#eab308"
        : "#ef4444";

  const circum = 2 * Math.PI * 68;
  const offset = result
    ? circum - (result.health_score / 100) * circum
    : circum;

  return (
    <div className="app">
      <header className="header">
        <div className="header-left">
          <div className="logo">EP</div>
          <div>
            <h1 className="header-title">EdgePredict AI</h1>
            <p className="header-subtitle">
              Browser-Based Vehicle Health Predictor
            </p>
          </div>
        </div>
        <div className="header-actions">
          <button
            type="button"
            className={`btn btn-sm simulation-toggle ${isSimulating ? "active" : ""}`}
            onClick={() => setIsSimulating((prev) => !prev)}
          >
            {isSimulating ? "⏱️ Live Simulation: ON" : "⏱️ Live Simulation: OFF"}
          </button>
          <button
            type="button"
            className={`btn btn-sm simulation-toggle ${isMuted ? "" : "active"}`}
            onClick={() => setIsMuted((prev) => !prev)}
            aria-label={isMuted ? "Enable voice alerts" : "Mute voice alerts"}
          >
            {isMuted ? "🔇" : "🔊"}
          </button>
          <div className={`status-badge ${loading ? "offline" : "online"}`}>
            <span className="dot" />
            <span>{loading ? "Loading Model..." : "AI Engine Ready"}</span>
          </div>
        </div>
      </header>

      <main className="main">
        <section className="panel inputs-panel">
          <div className="panel-header">
            <h2 className="panel-title">Sensor Inputs</h2>
            <div className="panel-actions">
              <button className="btn btn-sm btn-outline" onClick={fillNormal}>
                Normal
              </button>
              <button className="btn btn-sm btn-danger" onClick={fillAnomaly}>
                Anomaly Test
              </button>
            </div>
          </div>

          <div className="inputs-grid">
            {FEATURES.map((feat) => (
              <div className="input-group" key={feat}>
                <label htmlFor={feat}>{FEATURE_LABELS[feat]}</label>
                <input
                  id={feat}
                  type="number"
                  value={sensorData[feat]}
                  step={FEATURE_STEPS[feat]}
                  onChange={(e) => handleInputChange(feat, e.target.value)}
                />
              </div>
            ))}
          </div>

          <button
            className="btn btn-primary btn-full"
            onClick={() => void runPrediction()}
            disabled={loading || predicting}
          >
            {predicting
              ? "🔄 Running AI Inference..."
              : loading
                ? "⏳ Loading Model..."
                : "🚀 Run Prediction"}
          </button>
        </section>

        <section className="panel results-panel">
          <div className="panel-header">
            <h2 className="panel-title">AI Prediction Results</h2>
            {result && !result.is_anomaly && (
              <span className="badge badge-good">All Clear</span>
            )}
            {result && result.is_anomaly && (
              <span className="badge badge-bad">Anomaly Detected</span>
            )}
          </div>

          {error && <div className="error-banner">⚠️ {error}</div>}

          {!result && !error && (
            <div className="empty-state">
              <div className="empty-icon">🔬</div>
              <p>Enter sensor values and click Predict</p>
              <p className="empty-hint">
                The XGBoost ONNX model runs entirely in your browser
              </p>
            </div>
          )}

          {result && (
            <>
              <div className="results-grid">
                <div className="health-ring-section">
                  <div className="health-ring-container">
                    <svg viewBox="0 0 160 160" className="health-ring-svg">
                      <circle
                        className="bg-circle"
                        cx="80"
                        cy="80"
                        r="68"
                      />
                      <circle
                        className="progress-circle"
                        cx="80"
                        cy="80"
                        r="68"
                        stroke={healthColor}
                        strokeDasharray={circum}
                        strokeDashoffset={offset}
                      />
                    </svg>
                    <div className="health-ring-value">
                      <span className="health-number">
                        {result.health_score.toFixed(1)}
                      </span>
                      <span className="health-unit">%</span>
                      <span className="health-label">Health Score</span>
                    </div>
                  </div>

                  <div className={`status-text ${getStatusClass(result.health_score)}`}>
                    {result.health_score >= 80
                      ? "🟢 All Systems Normal"
                      : result.health_score >= 50
                        ? "🟡 Maintenance Recommended"
                        : "🔴 Immediate Attention Required"}
                  </div>
                </div>

                <div className="prediction-details">
                  <div className="detail-card">
                    <span className="detail-label">Predicted Status</span>
                    <span className="detail-value">{result.label_name}</span>
                  </div>
                  <div className="detail-card">
                    <span className="detail-label">Confidence</span>
                    <span className="detail-value">
                      {(result.confidence * 100).toFixed(1)}%
                    </span>
                  </div>
                  <div className="detail-card">
                    <span className="detail-label">Anomaly Type</span>
                    <span className="detail-value">
                      {result.is_anomaly
                        ? result.analysis.component
                        : "None"}
                    </span>
                  </div>
                  <div className="detail-card">
                    <span className="detail-label">Severity</span>
                    <span
                      className={`detail-value ${result.analysis.severity !== "none" ? `severity-${result.analysis.severity}` : ""}`}
                    >
                      {result.analysis.severity.charAt(0).toUpperCase() +
                        result.analysis.severity.slice(1)}
                    </span>
                  </div>
                </div>
              </div>

              <div className="visualizer-card visualizer-card-3d">
                <div className="visualizer-header">

                  <span>{result.is_anomaly ? "Live fault highlight" : "No active fault"}</span>
                </div>
                <CarViewer
                  anomalyType={getAnomalyKey(result.analysis.component)}
                  severity={result.analysis.severity}
                  isAnomaly={result.is_anomaly}
                  probabilities={result.probabilities}
                />
                <p className="visualizer-caption">
                  {result.is_anomaly
                    ? `Highlighted area: ${result.analysis.component}`
                    : "360° X-Ray view — rotate with mouse"}
                </p>
              </div>

              <div className="results-grid">
              </div>

              {/* ✨ FIXED RUL Card: Shows for both Normal and Anomaly ✨ */}
              {rulValue !== null && result && (
                <div className={`rul-card ${rulValue < 50 ? "critical" : rulValue < 120 ? "warning" : "healthy"}`}>
                  <div className="rul-header">
                    <div>
                      <h3 className="rul-title">⏳ Remaining Useful Life (RUL)</h3>
                      <p className="rul-subtitle">Estimated time before complete component failure</p>
                    </div>
                    <div className="rul-value-stack">
                      <span className="rul-value">{rulValue.toFixed(0)}</span>
                      <span className="rul-unit">Cycles</span>
                    </div>
                  </div>

                  <div className="rul-meter">
                    <div
                      className="rul-meter-fill"
                      style={{ width: `${Math.min(100, (rulValue / 200) * 100)}%` }}
                    />
                  </div>
                </div>
              )}

              {result.is_anomaly && (
                <div className={`alert-box ${result.analysis.severity} mt-4`}>
                  <span className="alert-icon">
                    {result.analysis.severity === "critical" ? "🚨" : "⚠️"}
                  </span>
                  <div>
                    <strong>{result.analysis.component}</strong> —{" "}
                    {result.analysis.message}
                  </div>
                </div>
              )}

              {result.analysis.details.anomalous_sensors.length > 0 && (
                <div className="anomaly-list">
                  <h3>Anomalous Readings</h3>
                  <div className="anomaly-grid">
                    {result.analysis.details.anomalous_sensors.map((s) => (
                      <div className="anomaly-item" key={s.sensor}>
                        <span className="anomaly-sensor">{s.sensor}</span>
                        <span className="anomaly-value">{formatSensorValue(s.value)}</span>
                        <span className="anomaly-range">
                          Normal: {s.threshold}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              <div className="probabilities-section">
                <h3>Class Probabilities</h3>
                <div className="prob-bars">
                  {(() => {
                    // Get sorted anomalies to find top 2
                    const sortedAnomalies = ["Engine", "Battery", "Temperature", "Sensor"]
                      .map((cls) => ({ cls, prob: result.probabilities[cls] ?? 0 }))
                      .sort((a, b) => b.prob - a.prob);

                    return Object.entries(result.probabilities).map(([cls, prob]) => {
                      let barColor = "#475569"; // default slate gray

                      if (cls === "Normal") {
                        barColor = "#475569"; // slate gray (no color)
                      } else if (result.is_anomaly) {
                        if (cls === sortedAnomalies[0].cls && sortedAnomalies[0].prob > 0) {
                          barColor = "#991b1b"; // Dark RED for top 1
                        } else if (cls === sortedAnomalies[1].cls && sortedAnomalies[1].prob > 0) {
                          barColor = "#ca8a04"; // Dark YELLOW for top 2
                        }
                      }

                      return (
                        <div className="prob-bar-row" key={cls}>
                          <span className="prob-label">{cls}</span>
                          <div className="prob-bar-track">
                            <div
                              className="prob-bar-fill"
                              style={{
                                width: `${Math.max(prob * 100, 1)}%`,
                                backgroundColor: barColor,
                              }}
                            />
                          </div>
                          <span className="prob-value">
                            {(prob * 100).toFixed(1)}%
                          </span>
                        </div>
                      );
                    });
                  })()}
                </div>
              </div>

              <div className="readings-section">
                <h3>Current Sensor Readings</h3>
                <div className="readings-grid">
                  {Object.entries(result.analysis.details.current_readings).map(
                    ([key, value]) => (
                      <div className="reading-item" key={key}>
                        <span className="reading-name">
                          {FEATURE_LABELS[key] ?? key}
                        </span>
                        <span className="reading-value">{formatSensorValue(value)}</span>
                      </div>
                    )
                  )}
                </div>
              </div>

              {result && result.predicted_label !== 0 && (
                <div className="assistant-card">
                  <div className="assistant-header">
                    <h3 className="assistant-title">🤖 GenAI Mechanic Assistant</h3>
                  </div>
                  <div className="assistant-actions">
                    <button
                      type="button"
                      className="btn btn-primary assistant-button"
                      onClick={handleAskMechanic}
                      disabled={isAskingAI}
                    >
                      {isAskingAI ? "⏳ Asking Gemini..." : "🛠️ Get Repair Plan"}
                    </button>

                    <div className="assistant-content">
                      {mechanicAdvice ? (
                        <div className="assistant-panel">
                          <div className="assistant-icon">✨</div>
                          <div className="assistant-copy-wrap">
                            <h4 className="assistant-subtitle">GenAI Action Plan</h4>
                            <div className="assistant-copy">
                              {mechanicAdvice}
                            </div>
                          </div>
                        </div>
                      ) : (
                        <div className="assistant-empty">
                          <p>
                            Click the button to get a 3-step actionable repair plan powered by Google Gemini AI.
                          </p>
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              )}

              <div className="action-buttons">
                <button
                  type="button"
                  className="btn btn-outline"
                  onClick={handleDownloadPDF}
                >
                  📄 Download Diagnostic Report
                </button>

                <button
                  type="button"
                  className="btn btn-primary"
                  onClick={() => void runPrediction()}
                  disabled={loading || predicting}
                >
                  Run Again
                </button>
              </div>
            </>
          )}
        </section>
      </main>

      <footer className="footer">
        <span>EdgePredict AI v1.0 — ONNX Runtime Web</span>
        <span>
          Model: XGBoost ·{" "}
          {loading ? "Loading..." : isModelLoaded() ? "Loaded" : "Not Loaded"}
        </span>
      </footer>
    </div>
  );
}

function getStatusClass(score: number): string {
  if (score >= 80) return "status-good";
  if (score >= 50) return "status-warning";
  return "status-critical";
}