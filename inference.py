import os
import joblib
import pandas as pd

INPUT_PATH = "/input/data/cicd_build_test_data.csv"
OUTPUT_PATH = "/output/predictions.csv"
MODEL_PATH = "/app/model.pkl"

DEFAULT_FEATURES = [
    "changed_files",
    "build_duration",
    "previous_test_failures",
    "dependency_changes",
    "previous_build_errors",
]


def main():
    if not os.path.exists(INPUT_PATH):
        raise FileNotFoundError(f"Input file not found at {INPUT_PATH}")

    bundle = joblib.load(MODEL_PATH)
    model = bundle["model"] if isinstance(bundle, dict) else bundle
    features = bundle["features"] if isinstance(bundle, dict) else DEFAULT_FEATURES

    df = pd.read_csv(INPUT_PATH)

    drop_cols = [col for col in ["build_status", "build_id"] if col in df.columns]
    X_infer = df.drop(columns=drop_cols)[features]

    predictions = model.predict(X_infer)
    probabilities = model.predict_proba(X_infer)[:, 1]

    result_df = pd.DataFrame()
    if "build_id" in df.columns:
        result_df["build_id"] = df["build_id"]
    result_df["predicted_build_status"] = predictions
    result_df["failure_or_success_prob"] = probabilities.round(4)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    result_df.to_csv(OUTPUT_PATH, index=False)
    print(f"Predictions written to {OUTPUT_PATH} ({len(result_df)} rows)")


if __name__ == "__main__":
    main()
