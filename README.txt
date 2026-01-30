<think>
First, the user wants a new README.txt file based on analyzing the code files: model.py, transform.py, etl.py, streamlit_app.py, dashboard.py, ingest.py.


## Examining code files  
- The user requested a new README.
</think># MRO-Insights AI Pipeline

**Predictive Maintenance Analytics for Remanufacturing & Overhaul Operations**

## 📌 Project Overview

MRO-Insights AI Pipeline is an end-to-end data engineering and analytics project designed to simulate predictive maintenance and operational insights for remanufactured engines and powertrain components. The pipeline ingests equipment and sensor data from sources like the AI4I Predictive Maintenance Dataset, processes it through automated ETL workflows, applies machine-learning-based failure prediction using a Random Forest classifier, and visualizes insights through interactive Streamlit dashboards.

This project demonstrates how historical and operational data can be transformed into actionable maintenance insights using modern data engineering and analytics practices, helping to reduce downtime, optimize maintenance schedules, and support decision-making in MRO (Maintenance, Repair, and Overhaul) environments.

## 🎯 Why This Project Is Relevant for MRO

MRO businesses rely heavily on timely maintenance and accurate failure prediction to:
- Prevent unexpected equipment breakdowns
- Reduce operational downtime
- Improve asset lifecycle management
- Optimize repair and overhaul schedules

This project mirrors real-world MRO use cases by showing how data from sensors (e.g., usage hours, temperature, pressure) and equipment IDs can be cleaned, transformed, and modeled to predict failures, with visualizations for real-time insights.

## 🧠 Key Features

- **Data Ingestion**: Load raw data from CSV files (e.g., AI4I dataset) and prepare it for processing.
- **Automated ETL Pipeline**: Clean and normalize equipment data, handling parsing errors and missing values.
- **Data Transformation**: Feature engineering, column dropping (e.g., irrelevant IDs), and train/test splitting for ML.
- **Predictive Modeling**: Train a Random Forest classifier to predict equipment failure risk based on sensor data.
- **Model Evaluation**: Generate classification reports for accuracy metrics.
- **Interactive Dashboards**: Two Streamlit apps for data visualization, failure distribution charts, and user-input-based risk predictions.
- **KPI Metrics**: Insights into failure frequency, risk scores, and data health (e.g., row counts after cleaning).

## 🛠️ Tech Stack

- **Programming**: Python (Pandas, NumPy, Scikit-learn, Joblib)
- **Data Engineering**: ETL Pipelines (CSV reading/writing, data cleaning), Error handling for malformed data
- **Machine Learning**: Random Forest Classifier for binary failure prediction (classification)
- **Visualization**: Streamlit (interactive dashboards), Matplotlib/Plotly (charts)
- **Tools**: Git, VS Code, Jupyter Notebook (for development)
- **Data Sources**: CSV files (e.g., AI4I Predictive Maintenance Dataset)

## 📁 File Structure and Descriptions

- **ingest.py**: Handles data ingestion by loading from "../data/ai4i_2020.csv" and saving to "../data/raw_ai4i.csv" for initial processing.
- **etl.py**: Performs ETL by reading "data/maintenance_data.csv", skipping bad lines, dropping NAs, and saving cleaned data to "data/cleaned_data.csv".
- **transform.py**: Transforms data by dropping irrelevant columns (e.g., "equipment_id"), selecting the "failures" target, and splitting into train/test sets using Scikit-learn.
- **model.py**: Trains a Random Forest model on transformed data, evaluates it, and saves the model to "data/failure_model.joblib".
- **dashboard.py**: Streamlit app for predictive dashboard; loads model and data, allows user input for failure risk prediction (probability output).
- **streamlit_app.py**: Simpler Streamlit app for data visualization; displays cleaned data and a bar chart of failure distribution.

## 🚀 How to Run

1. **Prerequisites**: Install dependencies (e.g., `pip install pandas scikit-learn streamlit joblib`).
2. **Data Setup**: Ensure CSV files like "data/maintenance_data.csv" and "../data/ai4i_2020.csv" exist.
3. **Run ETL**: Execute `python etl.py` to clean data.
4. **Run Model Training**: Execute `python model.py` to train and save the model.
5. **Run Dashboards**: 
   - For prediction dashboard: `streamlit run dashboard.py`
   - For visualization dashboard: `streamlit run streamlit_app.py`
6. **Ingest Data (if needed)**: Run `python ingest.py` to prepare raw data.

## 📊 Data Flow

1. **Ingest**: Load raw CSV data.
2. **ETL**: Clean data (handle errors, drop NAs).
3. **Transform**: Prepare features and target for ML.
4. **Model**: Train and evaluate classifier.
5. **Visualize**: Use dashboards for insights and predictions.

## 🔧 Notes and Assumptions

- The target column is "failures" (binary: 0/1 for no/yes failure).
- Irrelevant columns like "equipment_id" are dropped to avoid string-to-float errors in ML.
- Parsing errors in CSVs are handled by skipping bad lines; inspect and fix data manually for production.
- Dashboards assume the model and cleaned data are available in the "data/" directory.
- With small datasets (e.g., 5 rows after cleaning), model performance may be limited—use larger datasets for better results.
