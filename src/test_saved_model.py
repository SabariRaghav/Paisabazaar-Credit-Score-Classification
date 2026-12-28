import joblib
from pathlib import Path

# Locate the main project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Model file path
MODEL_PATH = PROJECT_ROOT / "models" / "credit_score_lightgbm.pkl"

# Check model file
if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

# Load saved model package
model_package = joblib.load(MODEL_PATH)

# Extract model information
model = model_package["model"]
feature_columns = model_package["feature_columns"]
target_classes = model_package["target_classes"]

print("=" * 50)
print("PAISABAAZAR CREDIT SCORE MODEL VERIFICATION")
print("=" * 50)

print("Model loaded successfully!")
print("Model type:", type(model).__name__)
print("Target classes:", target_classes)
print("Total input features:", len(feature_columns))
print("Feature names:", feature_columns[:5])

print("\nModel verification completed successfully!")
