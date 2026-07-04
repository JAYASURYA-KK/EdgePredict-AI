"""
EdgePredict AI - Model Training Pipeline
Trains Isolation Forest, Random Forest, and XGBoost models for
vehicle anomaly detection, then converts to ONNX for edge deployment.
"""

import os
import sys
import pickle
import warnings
import numpy as np
import pandas as pd

from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.preprocessing import StandardScaler

import xgboost as xgb

# ONNX conversion
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType

warnings.filterwarnings("ignore")

# Constants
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
LABEL_MAP = {0: "Normal", 1: "Engine", 2: "Battery", 3: "Temperature", 4: "Sensor"}
N_FEATURES = len(FEATURES)
MODEL_DIR = "models"
DATA_PATH = "data/vehicle_sensor_data.csv"


def load_and_prepare_data(path: str = DATA_PATH):
    """Load dataset and prepare features/labels."""
    print(f"\n[FOLDER] Loading dataset from {path}...")
    df = pd.read_csv(path)

    # Parse timestamp if it's a string
    if df["timestamp"].dtype == "object":
        df["timestamp"] = pd.to_datetime(df["timestamp"])

    X = df[FEATURES].values.astype(np.float32)
    y = df["label"].values

    print(f"   Dataset shape: {df.shape}")
    print(f"   Feature shape: {X.shape}")
    print(f"   Class distribution:")
    for label, count in zip(*np.unique(y, return_counts=True)):
        print(f"      {LABEL_MAP.get(label, f'Class {label}')}: {count}")

    return X, y, df


def train_isolation_forest(X_train):
    """Train Isolation Forest for unsupervised anomaly detection."""
    print("\n[TREE] Training Isolation Forest...")
    model = IsolationForest(
        n_estimators=200,
        contamination=0.15,  # ~15% anomalies
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train)
    return model


def train_random_forest(X_train, y_train):
    """Train Random Forest classifier."""
    print("\n[TREE] Training Random Forest...")
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=20,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)
    return model


def train_xgboost(X_train, y_train):
    """Train XGBoost classifier."""
    print("\n[BOLT] Training XGBoost...")
    model = xgb.XGBClassifier(
        n_estimators=200,
        max_depth=12,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1,
        eval_metric="mlogloss",
        use_label_encoder=False,
    )
    model.fit(X_train, y_train)
    return model


_onnx_results = {}  # Track which conversions succeeded

def convert_to_onnx(model, model_name: str, is_sklearn: bool = True):
    """Convert a trained model to ONNX format."""
    print(f"\n[SYNC] Converting {model_name} to ONNX...")
    onnx_path = os.path.join(MODEL_DIR, f"{model_name}.onnx")

    try:
        if is_sklearn:
            # Define input type for sklearn models
            initial_type = [("float_input", FloatTensorType([None, N_FEATURES]))]

            # Convert sklearn model to ONNX
            # Use target_opset to fix compatibility with newer sklearn versions
            onnx_model = convert_sklearn(model, initial_types=initial_type, target_opset={'ai.onnx.ml': 3})

            # Save ONNX model
            with open(onnx_path, "wb") as f:
                f.write(onnx_model.SerializeToString())
        else:
            # XGBoost has its own ONNX conversion via a different path
            # We'll save the native format and use onnxmltools if available
            try:
                import onnxmltools
                from onnxmltools.convert import convert_xgboost

                onnx_model = convert_xgboost(
                    model,
                    name=model_name,
                    initial_types=[("float_input", FloatTensorType([None, N_FEATURES]))],
                )
                with open(onnx_path, "wb") as f:
                    f.write(onnx_model.SerializeToString())
            except ImportError:
                # Fallback: use skl2onnx for XGBoost model
                print("   onnxmltools not available, using skl2onnx for XGBoost...")
                onnx_model = convert_sklearn(model, initial_types=[("float_input", FloatTensorType([None, N_FEATURES]))], target_opset={'ai.onnx.ml': 3})
                with open(onnx_path, "wb") as f:
                    f.write(onnx_model.SerializeToString())

        size_kb = os.path.getsize(onnx_path) / 1024
        print(f"   [OK] ONNX model saved: {onnx_path} ({size_kb:.1f} KB)")
        _onnx_results[model_name] = True
    except Exception as e:
        print(f"   [WARN] ONNX conversion failed for {model_name}: {e}")
        print(f"   Pickle model will be used for inference instead.")
        _onnx_results[model_name] = False
        return None
    return onnx_path


def save_pickle_model(model, model_name: str):
    """Save model as pickle for backup/inference."""
    path = os.path.join(MODEL_DIR, f"{model_name}.pkl")
    with open(path, "wb") as f:
        pickle.dump(model, f)
    print(f"   [BOX] Pickle model saved: {path}")
    return path


def evaluate_model(model, X_test, y_test, model_name: str, is_unsupervised: bool = False):
    """Evaluate model performance."""
    print(f"\n[CHART] Evaluating {model_name}...")

    if is_unsupervised:
        # Isolation Forest: -1 = anomaly, 1 = normal -> convert to 0=normal, 1=anomaly
        y_pred = model.predict(X_test)
        y_pred_binary = np.where(y_pred == -1, 1, 0)
        # For multi-class, we treat any anomaly (1-4) as anomaly=1
        y_test_binary = np.where(y_test > 0, 1, 0)
        acc = accuracy_score(y_test_binary, y_pred_binary)
        print(f"   Binary Anomaly Detection Accuracy: {acc:.4f}")
        return y_pred_binary
    else:
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        print(f"   Multi-class Accuracy: {acc:.4f}")
        print(f"\n   Classification Report:")
        print(classification_report(y_test, y_pred, target_names=list(LABEL_MAP.values())))
        return y_pred


def main():
    print("=" * 60)
    print("   EdgePredict AI - Model Training Pipeline")
    print("=" * 60)

    # Ensure model directory exists
    os.makedirs(MODEL_DIR, exist_ok=True)

    # 1. Load and prepare data
    X, y, df = load_and_prepare_data()

    # 2. Split data (stratified to preserve class distribution)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\n   Training samples: {len(X_train)}")
    print(f"   Testing samples: {len(X_test)}")

    # 3. Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Save scaler for later use
    scaler_path = os.path.join(MODEL_DIR, "scaler.pkl")
    with open(scaler_path, "wb") as f:
        pickle.dump(scaler, f)
    print(f"   [BOX] Scaler saved: {scaler_path}")

    # 4. Train models
    models = {}

    # Isolation Forest (unsupervised)
    print("\n" + "-" * 50)
    print("MODEL 1: Isolation Forest")
    print("-" * 50)
    if_model = train_isolation_forest(X_train_scaled)
    evaluate_model(if_model, X_test_scaled, y_test, "Isolation Forest", is_unsupervised=True)
    save_pickle_model(if_model, "isolation_forest")
    convert_to_onnx(if_model, "isolation_forest", is_sklearn=True)
    models["isolation_forest"] = if_model

    # Random Forest
    print("\n" + "-" * 50)
    print("MODEL 2: Random Forest")
    print("-" * 50)
    rf_model = train_random_forest(X_train_scaled, y_train)
    evaluate_model(rf_model, X_test_scaled, y_test, "Random Forest")
    save_pickle_model(rf_model, "random_forest")
    convert_to_onnx(rf_model, "random_forest", is_sklearn=True)
    models["random_forest"] = rf_model

    # XGBoost
    print("\n" + "-" * 50)
    print("MODEL 3: XGBoost")
    print("-" * 50)
    xgb_model = train_xgboost(X_train_scaled, y_train)
    evaluate_model(xgb_model, X_test_scaled, y_test, "XGBoost")
    save_pickle_model(xgb_model, "xgboost")
    convert_to_onnx(xgb_model, "xgboost", is_sklearn=False)
    models["xgboost"] = xgb_model

    # 5. Summary
    print("\n" + "=" * 60)
    print("   [OK] Training Complete!")
    print("=" * 60)
    print(f"\n   Models saved to: {MODEL_DIR}/")
    for name in models:
        onnx_status = "ONNX" if _onnx_results.get(name) else "pickle-only"
        print(f"      * {name}.pkl ({onnx_status})")
    print(f"      * scaler.pkl")
    print(f"\n   Feature order: {FEATURES}")
    print(f"\n   To use for inference, run the FastAPI server:")
    print("   uvicorn backend.main:app --host 0.0.0.0 --port 8000")


if __name__ == "__main__":
    main()
