import pandas as pd
import streamlit as st

st.title("MRO-Insights AI Dashboard")

df = pd.read_csv("data/cleaned_data.csv")

st.subheader("Equipment Health Data")
st.dataframe(df)

st.subheader("Failure Distribution")
st.bar_chart(df["failures"].value_counts())
