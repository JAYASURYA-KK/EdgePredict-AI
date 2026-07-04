import * as ort from "onnxruntime-web";
import { type SensorData, FEATURES } from "./config";

const RUL_MODEL_FEATURE_COUNT = 15;
const MAX_RUL_CYCLES = 200;

let rulSession: ort.InferenceSession | null = null;

// RUL Model load pandrom
export async function loadRULModel() {
  if (rulSession) return;
  try {
    const modelPath = new URL("/fd001_rul_xgb.onnx", window.location.origin).href;
    rulSession = await ort.InferenceSession.create(modelPath, {
      executionProviders: ["wasm"],
    });
    console.log("[OK] RUL Model loaded successfully");
  } catch (err) {
    console.error("Failed to load RUL model:", err);
  }
}

function computeFallbackRUL(healthScore: number, severity: string): number {
  const normalizedSeverity = severity?.toLowerCase() ?? "warning";
  const multiplier =
    normalizedSeverity === "critical"
      ? 1.2
      : normalizedSeverity === "warning"
      ? 1.6
      : 2.0;

  const baseRUL = Math.round(healthScore * multiplier);
  const minRUL =
    normalizedSeverity === "critical"
      ? 5
      : normalizedSeverity === "warning"
      ? 20
      : 80;

  return Math.max(minRUL, Math.min(MAX_RUL_CYCLES, baseRUL));
}

// RUL Predict pandrom
export async function predictRUL(
  data: SensorData,
  healthScore: number,
  severity: string
): Promise<number> {
  if ((FEATURES.length as number) !== RUL_MODEL_FEATURE_COUNT) {
    console.warn(
      `[RUL] frontend has ${FEATURES.length} features but RUL model expects ${RUL_MODEL_FEATURE_COUNT}; using heuristic fallback.`
    );
    return computeFallbackRUL(healthScore, severity);
  }

  if (!rulSession) await loadRULModel();
  if (!rulSession) return computeFallbackRUL(healthScore, severity);

  const realFeatures = FEATURES.map((f) => data[f] ?? 0);
  const paddedFeatures = [...realFeatures];
  while (paddedFeatures.length < RUL_MODEL_FEATURE_COUNT) {
    paddedFeatures.push(0);
  }

  try {
    const inputTensor = new ort.Tensor(
      "float32",
      new Float32Array(paddedFeatures),
      [1, RUL_MODEL_FEATURE_COUNT]
    );
    const feeds: Record<string, ort.Tensor> = {};
    const inputName = rulSession.inputNames?.[0] ?? "input";
    feeds[inputName] = inputTensor;

    const results = await rulSession.run(feeds);
    const outputName = rulSession.outputNames?.[0] ?? "output";
    const rulOutput = results[outputName];

    let predictedRUL = 0;
    if (rulOutput && rulOutput.data && rulOutput.data.length > 0) {
      predictedRUL = Number(rulOutput.data[0]);
    }

    if (!Number.isFinite(predictedRUL) || predictedRUL <= 0) {
      return computeFallbackRUL(healthScore, severity);
    }

    return Math.max(0, Math.min(MAX_RUL_CYCLES, Math.round(predictedRUL)));
  } catch (err) {
    console.warn("[RUL] model inference failed, using fallback:", err);
    return computeFallbackRUL(healthScore, severity);
  }
}
