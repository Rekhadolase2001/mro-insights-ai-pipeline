# transform.py
import pandas as pd
from sklearn.model_selection import train_test_split

def transform(df):
    print("Columns in input df:", df.columns.tolist())  # Debug: Print input columns
    
    df2 = df.copy()
    # Example: rename, drop irrelevant
    df2 = df2.dropna()
    
    print("Columns in df2 after dropna():", df2.columns.tolist())  # Debug: Print after transformations
    
    # Target column
    target_col = "failures"
    
    if target_col not in df2.columns:
        possible_cols = [col for col in df2.columns if col.lower() == target_col.lower()]
        if possible_cols:
            target_col = possible_cols[0]
            print(f"Auto-detected target column as '{target_col}'")
        else:
            raise KeyError(f"Column '{target_col}' not found in df2. Available columns: {df2.columns.tolist()}. "
                           "Check the CSV file header.")
    
    # Drop target and irrelevant columns (e.g., 'equipment_id' is a string ID, not a feature)
    columns_to_drop = [target_col, "equipment_id"]
    X = df2.drop(columns=columns_to_drop)
    y = df2[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    return X_train, X_test, y_train, y_test

if __name__ == "__main__":
    raw = pd.read_csv("data/maintenance_data.csv")
    X_train, X_test, y_train, y_test = transform(raw)
    print("Train shape:", X_train.shape)