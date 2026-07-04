"""
EdgePredict AI - Standalone ONNX Converter
Converts existing pickle models to ONNX format without retraining.
"""

import os
import pickle
import warnings
import numpy as np

# ONNX conversion
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType

warnings.filterwarnings("ignore")

MODEL_DIR = "models"
N_FEATURES = 8

MODELS_TO_CONVERT = [
    {"model_name": "isolation_forest", "is_sklearn": True},
    {"model_name": "random_forest", "is_sklearn": True},
    {"model_name": "xgboost", "is_sklearn": False},  # uses onnxmltools
]


def convert_sklearn_model(model, model_name: str) -> bool:
    """Convert a scikit-learn model to ONNX using skl2onnx."""
    onnx_path = os.path.join(MODEL_DIR, f"{model_name}.onnx")
    initial_type = [("float_input", FloatTensorType([None, N_FEATURES]))]

    onnx_model = convert_sklearn(
        model,
        initial_types=initial_type,
        target_opset={'': 15, 'ai.onnx.ml': 3},
    )

    with open(onnx_path, "wb") as f:
        f.write(onnx_model.SerializeToString())

    size_kb = os.path.getsize(onnx_path) / 1024
    print(f"   [OK] ONNX model saved: {onnx_path} ({size_kb:.1f} KB)")
    return True


def convert_xgboost_model(model, model_name: str) -> bool:
    """Convert XGBoost model to ONNX using onnxmltools."""
    onnx_path = os.path.join(MODEL_DIR, f"{model_name}.onnx")

    from onnxmltools.convert import convert_xgboost
    from onnxmltools.convert.common.data_types import FloatTensorType as OnnxFloatTensorType

    onnx_model = convert_xgboost(
        model,
        name=model_name,
        initial_types=[("float_input", OnnxFloatTensorType([None, N_FEATURES]))],
    )
    with open(onnx_path, "wb") as f:
        f.write(onnx_model.SerializeToString())

    size_kb = os.path.getsize(onnx_path) / 1024
    print(f"   [OK] ONNX model saved: {onnx_path} ({size_kb:.1f} KB)")
    return True


def convert_model(model_name: str, is_sklearn: bool = True) -> bool:
    """Load pickle model and convert to ONNX."""
    pkl_path = os.path.join(MODEL_DIR, f"{model_name}.pkl")

    if not os.path.exists(pkl_path):
        print(f"   [SKIP] Pickle model not found: {pkl_path}")
        return False

    print(f"\n[SYNC] Loading {model_name} from pickle...")
    with open(pkl_path, "rb") as f:
        model = pickle.load(f)
    print(f"   [OK] Loaded: {pkl_path} ({type(model).__name__})")

    print(f"   Converting to ONNX...")
    if is_sklearn:
        return convert_sklearn_model(model, model_name)
    else:
        return convert_xgboost_model(model, model_name)


def verify_onnx_model(model_name: str) -> bool:
    """Verify ONNX model loads correctly with onnxruntime."""
    onnx_path = os.path.join(MODEL_DIR, f"{model_name}.onnx")
    if not os.path.exists(onnx_path):
        return False

    try:
        import onnxruntime as ort

        session = ort.InferenceSession(onnx_path)
        input_name = session.get_inputs()[0].name
        input_shape = session.get_inputs()[0].shape
        output_names = [o.name for o in session.get_outputs()]
        print(f"   [VERIFY] {model_name}.onnx loads OK")
        print(f"      Input : {input_name} shape={input_shape}")
        print(f"      Outputs: {output_names}")

        # Quick smoke test with dummy data
        dummy = np.random.randn(1, N_FEATURES).astype(np.float32)
        result = session.run(None, {input_name: dummy})
        for i, name in enumerate(output_names):
            print(f"      {name}: shape={np.array(result[i]).shape}")
        return True

    except Exception as e:
        print(f"   [VERIFY FAIL] {onnx_path}: {e}")
        return False


def main():
    print("=" * 60)
    print("   EdgePredict AI - Standalone ONNX Converter")
    print("=" * 60)
    print(f"\n   Model directory: {os.path.abspath(MODEL_DIR)}")
    print(f"   Feature count:   {N_FEATURES}")

    success_count = 0
    for model_info in MODELS_TO_CONVERT:
        if convert_model(**model_info):
            success_count += 1

    print("\n" + "-" * 50)
    print("   Verification Phase")
    print("-" * 50)

    verify_count = 0
    for model_info in MODELS_TO_CONVERT:
        name = model_info["model_name"]
        if verify_onnx_model(name):
            verify_count += 1

    print("\n" + "=" * 60)
    print(f"   [OK] Conversion Complete!")
    print("=" * 60)
    print(f"\n   Converted: {success_count}/{len(MODELS_TO_CONVERT)} models")
    print(f"   Verified:  {verify_count}/{len(MODELS_TO_CONVERT)} models")

    if success_count > 0:
        print(f"\n   ONNX models in {MODEL_DIR}/:")
        for model_info in MODELS_TO_CONVERT:
            name = model_info["model_name"]
            onnx_path = os.path.join(MODEL_DIR, f"{name}.onnx")
            if os.path.exists(onnx_path):
                size = os.path.getsize(onnx_path) / 1024
                print(f"      * {name}.onnx ({size:.1f} KB)")

    print(f"\n   Pickle models remain as fallback.")
    print(f"   Run the FastAPI server to use ONNX models:")
    print(f"      uvicorn backend.main:app --host 0.0.0.0 --port 8000")


if __name__ == "__main__":
    main()
