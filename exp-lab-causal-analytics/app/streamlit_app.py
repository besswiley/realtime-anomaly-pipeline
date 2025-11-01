import streamlit as st
import pandas as pd
from src.experiments.analysis import analyze_experiment
from src.experiments.sim import simulate

st.set_page_config(page_title="Experiment Lab", layout="wide")
st.title("Experiment & Causal Analytics Lab")

tab1, tab2 = st.tabs(["Analyze CSV", "Simulate"])

with tab1:
    st.subheader("Upload Experiment CSV")
    st.write("Required columns: unit_id, group (control/treatment), metric, timestamp")
    file = st.file_uploader("CSV", type=["csv"])
    if file:
        df = pd.read_csv(file)
        method = st.selectbox("Method", ["t-test","welch","nonparametric"])
        res = analyze_experiment(df, method=method)
        st.json(res)

with tab2:
    st.subheader("Simulate Experiment")
    n = st.slider("n per group", 100, 10000, 1000, 100)
    lift = st.slider("True lift (%)", -20, 50, 5, 1)
    sim = simulate(n=n, lift=lift/100.0)
    st.dataframe(sim.head())
