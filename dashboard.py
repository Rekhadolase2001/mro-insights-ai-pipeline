# dashboard.py
import streamlit as st
import pandas as pd
import joblib

from transform import transform

@st.cache_data
def load_model():
    model = joblib.load("data/failure_model.joblib")
    return model

@st.cache_data
def load_data():
    return pd.read_csv("data/raw_ai4i.csv")

def main():
    st.title("MRO-Insights: Predictive Maintenance Dashboard")
    df = load_data()
    st.dataframe(df.head())

    st.subheader("Failure Risk Predictions")
    model = load_model()

    # Collect input from user
    cols = st.columns(len(df.columns) - 1)
    inputs = {}
    for i, col in enumerate(df.columns.drop("machine_failure")):
        value = cols[i].number_input(f"{col}", float(df[col].min()), float(df[col].max()), float(df[col].mean()))
        inputs[col] = value

    input_df = pd.DataFrame([inputs])
    pred = model.predict_proba(input_df)[0][1]  # probability of failure
    st.write(f"🔧 Predicted Failure Risk: **{pred:.2%}**")

if __name__ == "__main__":
    main()
