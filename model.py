# model.py
import joblib
import os  # Added for directory creation
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

def train(X_train, y_train):
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    return model

def evaluate(model, X_test, y_test):
    preds = model.predict(X_test)
    print(classification_report(y_test, preds))

if __name__ == "__main__":
    import pandas as pd
    from transform import transform
    
    try:
        df = pd.read_csv("data/maintenance_data.csv", on_bad_lines='skip', sep=',', engine='python')
        print(f"Loaded {len(df)} rows from CSV (bad lines skipped).")
        print("Columns in df:", df.columns.tolist())
    except FileNotFoundError:
        print("Error: 'data/maintenance_data.csv' not found. Check the file path.")
        exit(1)
    except pd.errors.ParserError as e:
        print(f"CSV parsing error: {e}. Inspect the file for formatting issues.")
        exit(1)
    
    X_train, X_test, y_train, y_test = transform(df)
    model = train(X_train, y_train)
    evaluate(model, X_test, y_test)
    
    # Ensure the data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Updated path: Save to 'data/failure_model.joblib' (same level as CSV)
    joblib.dump(model, "data/failure_model.joblib")
    print("Model saved to 'data/failure_model.joblib'")