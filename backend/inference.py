"""
EdgePredict AI - ONNX Inference Engine
Runs predictions using ONNX Runtime for edge deployment.
"""

import os
import pickle
import numpy as np
from typing import List, Tuple, Optional

try:
    import onnxruntime as ort
    ONNX_AVAILABLE = True
except ImportError:
    ONNX_AVAILABLE = False

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models")

FEATURES = [
    "engine_rpm",
    "coolant_temp",
    "battery_voltage",
    "fuel_pressure",
    "intake_air_temp",
    "o2_sensor_voltage",
    "throttle_position",
    "speed",
]

LABEL_NAMES = {0: "Normal", 1: "Engine", 2: "Battery", 3: "Temperature", 4: "Sensor"}
ANOMALY_COMPONENTS = {
    1: "Engine",
    2: "Battery", 
    3: "Cooling System",
    4: "Sensor System",
}
ANOMALY_MESSAGES = {
    1: "Engine anomaly detected - possible misfire or overheating",
    2: "Battery system failure - low voltage detected",
    3: "Cooling system problem - abnormal temperature readings",
    4: "Sensor malfunction - erratic sensor readings detected",
}


class EdgePredictor:
    """
    ONNX-based edge inference engine.
    Runs locally without cloud connectivity.
    """

    def __init__(self, model_name: str = "xgboost"):
        self.model_name = model_name
        self.session = None
        self.scaler = None
        self.input_name = None
        self.load_model()

    def load_model(self):
        """Load ONNX model and scaler."""
        onnx_path = os.path.join(MODEL_DIR, f"{self.model_name}.onnx")
        scaler_path = os.path.join(MODEL_DIR, "scaler.pkl")

        if not os.path.exists(scaler_path):
            raise FileNotFoundError(f"Scaler not found: {scaler_path}")

        # Try ONNX first, fall back to pickle
        if ONNX_AVAILABLE and os.path.exists(onnx_path):
            try:
                self.session = ort.InferenceSession(onnx_path)
                self.input_name = self.session.get_inputs()[0].name
                print(f"[OK] ONNX model loaded: {onnx_path}")
            except Exception as e:
                print(f"[WARN] ONNX load failed: {e}, falling back to pickle")
                self.session = None
        else:
            print("[WARN] ONNX model not available, using pickle fallback")

        if self.session is None:
            self._load_pickle_fallback()

        # Load scaler
        with open(scaler_path, "rb") as f:
            self.scaler = pickle.load(f)
        print(f"[OK] Scaler loaded: {scaler_path}")

    def _load_pickle_fallback(self):
        """Fallback to pickle model if ONNX is not available."""
        pkl_path = os.path.join(MODEL_DIR, f"{self.model_name}.pkl")
        if os.path.exists(pkl_path):
            with open(pkl_path, "rb") as f:
                self._pickle_model = pickle.load(f)
            print(f"[OK] Pickle model loaded: {pkl_path}")
        else:
            raise FileNotFoundError(f"No model found at {pkl_path}")

    def predict(self, features: np.ndarray) -> Tuple[int, float, np.ndarray]:
        """
        Run prediction on input features.

        Args:
            features: numpy array of shape (n_samples, 8) with feature values

        Returns:
            (predicted_label, confidence, probabilities)
        """
        # Ensure 2D array
        if features.ndim == 1:
            features = features.reshape(1, -1)

        # Scale features
        features_scaled = self.scaler.transform(features)

        if self.session is not None:
            # ONNX inference
            ort_inputs = {self.input_name: features_scaled.astype(np.float32)}
            ort_outputs = self.session.run(None, ort_inputs)

            # Output might be label or probabilities
            output = ort_outputs[0]
            if output.ndim == 2 and output.shape[1] > 1:
                # Probability output
                probabilities = output[0]
                predicted_label = int(np.argmax(probabilities))
                confidence = float(np.max(probabilities))
            else:
                # Label output
                predicted_label = int(output[0])
                probabilities = np.zeros(5)
                probabilities[predicted_label] = 1.0
                confidence = 1.0
        else:
            # Pickle fallback
            if hasattr(self._pickle_model, "predict_proba"):
                probabilities = self._pickle_model.predict_proba(features_scaled)[0]
                predicted_label = int(np.argmax(probabilities))
                confidence = float(np.max(probabilities))
            else:
                pred = self._pickle_model.predict(features_scaled)[0]
                # For Isolation Forest: -1 = anomaly
                if pred == -1:
                    predicted_label = 1  # Treat as engine anomaly
                    confidence = 0.7
                else:
                    predicted_label = 0
                probabilities = np.zeros(5)
                probabilities[predicted_label] = confidence

        return predicted_label, confidence, probabilities

    def compute_health_score(self, features: np.ndarray) -> float:
        """
        Compute a health score (0-100) based on prediction.

        Args:
            features: numpy array of shape (8,) with feature values

        Returns:
            health_score: 0-100 where 100 is perfectly healthy
        """
        predicted_label, confidence, probabilities = self.predict(features)

        if predicted_label == 0:
            # Normal - score based on confidence
            base_score = 95.0
            confidence_factor = confidence * 5.0  # 0-5 bonus
        else:
            # Anomaly - score drops significantly
            severity_map = {
                1: 0.35,  # Engine: severe
                2: 0.25,  # Battery: critical
                3: 0.30,  # Temperature: severe
                4: 0.45,  # Sensor: moderate
            }
            severity = severity_map.get(predicted_label, 0.3)
            base_score = 100.0 * (1.0 - severity * (1.0 - confidence * 0.3))

        health_score = max(0.0, min(100.0, base_score))
        return round(health_score, 2)

    def analyze_anomaly(self, label: int, features: np.ndarray) -> dict:
        """
        Provide detailed analysis of an anomaly.

        Args:
            label: Predicted label (1-4)
            features: Input feature values

        Returns:
            dict with component, message, severity, and details
        """
        if label == 0:
            return {
                "component": "All Systems",
                "status": "Healthy",
                "severity": "none",
                "message": "All vehicle systems operating normally.",
            }

        component = ANOMALY_COMPONENTS.get(label, "Unknown")
        message = ANOMALY_MESSAGES.get(label, "Unknown anomaly detected")

        severity_map = {1: "critical", 2: "critical", 3: "warning", 4: "warning"}
        severity = severity_map.get(label, "warning")

        # Provide specific readings that triggered the alert
        details = self._get_anomaly_details(label, features)

        return {
            "component": component,
            "status": "Fault Detected",
            "severity": severity,
            "message": message,
            "details": details,
        }

    def _get_anomaly_details(self, label: int, features: np.ndarray) -> dict:
        """Get specific sensor readings that indicate the anomaly."""
        if features.ndim > 1:
            features = features[0]

        readings = {}
        for i, name in enumerate(FEATURES):
            if i < len(features):
                readings[name] = round(float(features[i]), 2)

        thresholds = {
            "engine_rpm": {"normal": (600, 3500), "unit": "RPM"},
            "coolant_temp": {"normal": (75, 105), "unit": "°C"},
            "battery_voltage": {"normal": (12.0, 14.8), "unit": "V"},
            "fuel_pressure": {"normal": (25, 85), "unit": "PSI"},
            "intake_air_temp": {"normal": (15, 55), "unit": "°C"},
            "o2_sensor_voltage": {"normal": (0.05, 0.95), "unit": "V"},
            "throttle_position": {"normal": (0, 100), "unit": "%"},
            "speed": {"normal": (0, 130), "unit": "km/h"},
        }

        anomalous_readings = []
        for name, value in readings.items():
            if name in thresholds:
                low, high = thresholds[name]["normal"]
                if value < low or value > high:
                    anomalous_readings.append({
                        "sensor": name,
                        "value": value,
                        "threshold": f"{low}-{high} {thresholds[name]['unit']}",
                        "status": "ABNORMAL",
                    })

        return {
            "current_readings": readings,
            "anomalous_sensors": anomalous_readings,
        }

    def get_status_summary(self) -> dict:
        """Get model metadata summary."""
        return {
            "model": self.model_name,
            "edge_ai": True,
            "onnx_runtime": ONNX_AVAILABLE,
            "features": FEATURES,
            "label_mapping": LABEL_NAMES,
        }


# Singleton predictor instance
_predictor: Optional[EdgePredictor] = None


def get_predictor(model_name: str = "xgboost") -> EdgePredictor:
    """Get or create the singleton predictor."""
    global _predictor
    if _predictor is None or _predictor.model_name != model_name:
        _predictor = EdgePredictor(model_name)
    return _predictor


def predict_from_dict(data: dict) -> dict:
    """
    Run prediction from a dictionary of sensor values.

    Args:
        data: dict with feature keys

    Returns:
        dict with prediction results
    """
    predictor = get_predictor()

    # Extract features in correct order
    features = np.array([[data.get(f, 0.0) for f in FEATURES]], dtype=np.float32)

    # Run prediction
    label, confidence, probabilities = predictor.predict(features)
    health_score = predictor.compute_health_score(features)
    analysis = predictor.analyze_anomaly(label, features)

    return {
        "predicted_label": int(label),
        "label_name": LABEL_NAMES.get(label, "Unknown"),
        "health_score": health_score,
        "confidence": round(float(confidence), 4),
        "is_anomaly": int(label != 0),
        "analysis": analysis,
        "probabilities": {
            LABEL_NAMES.get(i, str(i)): round(float(p), 4)
            for i, p in enumerate(probabilities)
        },
    }


if __name__ == "__main__":
    # Test the inference engine
    print("Testing EdgePredict AI Inference Engine...\n")

    # Test with normal data
    normal_data = {
        "engine_rpm": 1500.0,
        "coolant_temp": 90.0,
        "battery_voltage": 13.2,
        "fuel_pressure": 55.0,
        "intake_air_temp": 35.0,
        "o2_sensor_voltage": 0.5,
        "throttle_position": 25.0,
        "speed": 60.0,
    }
    result = predict_from_dict(normal_data)
    print(f"Normal Data → Health: {result['health_score']}% | Status: {result['label_name']}")

    # Test with anomaly data
    anomaly_data = {
        "engine_rpm": 4500.0,
        "coolant_temp": 120.0,
        "battery_voltage": 11.0,
        "fuel_pressure": 55.0,
        "intake_air_temp": 35.0,
        "o2_sensor_voltage": 0.5,
        "throttle_position": 25.0,
        "speed": 60.0,
    }
    result = predict_from_dict(anomaly_data)
    print(f"Anomaly Data → Health: {result['health_score']}% | Status: {result['label_name']}")
    print(f"   Alert: {result['analysis']['message']}")
