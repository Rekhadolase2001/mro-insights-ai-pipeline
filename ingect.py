# ingest.py
import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

if __name__ == "__main__":
    df = load_data("../data/ai4i_2020.csv")
    print(df.head())
    df.to_csv("../data/raw_ai4i.csv", index=False)
