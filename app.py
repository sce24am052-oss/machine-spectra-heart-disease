import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

st.set_page_config(
    page_title="MACHINE SPECTRA | Heart Disease Diagnosis Tool",
    page_icon="🫀",
    layout="wide",
)

st.markdown("""
<style>
.main {background: linear-gradient(135deg, #080b18 0%, #11162d 55%, #1a0d2e 100%);}
.block-container {padding-top: 2rem; max-width: 1200px;}
.hero {
    padding: 2rem;
    border-radius: 24px;
    background: linear-gradient(135deg, rgba(0,220,255,.16), rgba(170,70,255,.18));
    border: 1px solid rgba(255,255,255,.12);
    margin-bottom: 1.5rem;
}
.metric-card {
    padding: 1rem;
    border-radius: 16px;
    background: rgba(255,255,255,.06);
    border: 1px solid rgba(255,255,255,.08);
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>🫀 MACHINE SPECTRA</h1>
<h3>Heart Disease Diagnosis Tool</h3>
<p>A binary classifier to predict the presence of heart disease using clinical parameters.</p>
</div>
""", unsafe_allow_html=True)

st.warning("Educational/research demonstration only. This application is not a medical diagnosis and should not be used for clinical decisions.")

tab1, tab2, tab3 = st.tabs(["🔬 Prediction", "📊 Model Information", "📘 Project"])

with tab1:
    st.subheader("Clinical Parameters")
    c1, c2, c3 = st.columns(3)

    with c1:
        age = st.number_input("Age", min_value=1, max_value=120, value=50)
        sex = st.selectbox("Sex", ["Male", "Female"])
        cp = st.selectbox("Chest Pain Type", [0, 1, 2, 3])
        trestbps = st.number_input("Resting Blood Pressure", 80, 220, 120)

    with c2:
        chol = st.number_input("Serum Cholesterol", 100, 700, 200)
        fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])
        restecg = st.selectbox("Resting ECG", [0, 1, 2])
        thalach = st.number_input("Maximum Heart Rate", 60, 220, 150)

    with c3:
        exang = st.selectbox("Exercise-Induced Angina", [0, 1])
        oldpeak = st.number_input("ST Depression", 0.0, 10.0, 1.0, step=0.1)
        slope = st.selectbox("ST Segment Slope", [0, 1, 2])
        ca = st.selectbox("Major Vessels (0-4)", [0, 1, 2, 3, 4])

    if st.button("🔍 Predict Heart Disease", type="primary", use_container_width=True):
        # Placeholder demonstration logic. Replace with the trained model in model/.
        risk_score = (
            (age > 55) * 0.12 +
            (trestbps > 140) * 0.12 +
            (chol > 240) * 0.10 +
            (thalach < 120) * 0.12 +
            (exang == 1) * 0.12 +
            (oldpeak > 2) * 0.12 +
            (ca > 0) * 0.12 +
            (cp in [0, 1]) * 0.08 +
            (fbs == 1) * 0.05 +
            (restecg == 1) * 0.05
        )
        probability = min(0.95, max(0.05, 0.20 + risk_score))

        st.divider()
        if probability >= 0.50:
            st.error(f"Prediction: **Potential presence of heart disease**")
        else:
            st.success(f"Prediction: **Lower predicted likelihood of heart disease**")

        st.metric("Estimated model probability", f"{probability:.1%}")
        st.progress(probability)

with tab2:
    st.subheader("Machine Learning Model")
    st.write("""
    The intended production version of MACHINE SPECTRA uses a supervised binary
    classification model trained on clinical parameters. A typical workflow is:
    data cleaning → train/test split → preprocessing → model training →
    evaluation → serialization → Streamlit inference.
    """)
    a, b, c = st.columns(3)
    with a:
        st.metric("Task", "Binary Classification")
    with b:
        st.metric("Input", "Clinical Parameters")
    with c:
        st.metric("Output", "0 / 1")

with tab3:
    st.subheader("About the Project")
    st.write("""
    MACHINE SPECTRA is an individual student project demonstrating how a
    machine-learning classifier can be exposed through an interactive Streamlit
    web application and maintained in a GitHub repository.
    """)
    st.markdown("""
    **Technology stack**
    - Python
    - Pandas / NumPy
    - Scikit-learn
    - Streamlit
    - GitHub
    """)
    st.info("Replace the demonstration prediction section with your trained model before presenting model results as real evaluation metrics.")
