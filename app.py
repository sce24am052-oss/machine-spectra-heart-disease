import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="MACHINE SPECTRA | Cardiac AI",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Orbitron:wght@500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 10%, rgba(0, 217, 255, 0.10), transparent 25%),
        radial-gradient(circle at 90% 10%, rgba(160, 70, 255, 0.12), transparent 25%),
        radial-gradient(circle at 50% 90%, rgba(0, 255, 180, 0.06), transparent 30%),
        #070a14;
    color: #f4f7ff;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background:
        linear-gradient(180deg, #080c19 0%, #0b1020 60%, #100a1c 100%);
    border-right: 1px solid rgba(255,255,255,.08);
}

section[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

.sidebar-logo {
    text-align: center;
    padding: 15px 5px 25px 5px;
}

.sidebar-logo .heart {
    font-size: 42px;
    filter: drop-shadow(0 0 15px rgba(0,220,255,.7));
}

.sidebar-logo h2 {
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 2px;
    margin: 8px 0 2px;
}

.sidebar-logo p {
    color: #75809a;
    font-size: 11px;
    letter-spacing: 2px;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    padding: 30px;
    border-radius: 28px;
    background:
        linear-gradient(
            135deg,
            rgba(0, 220, 255, .13),
            rgba(105, 55, 255, .14),
            rgba(255, 50, 150, .08)
        );
    border: 1px solid rgba(255,255,255,.10);
    box-shadow:
        0 25px 80px rgba(0,0,0,.30),
        inset 0 0 40px rgba(0,220,255,.025);
    margin-bottom: 25px;
}

.hero:after {
    content: "";
    position: absolute;
    width: 350px;
    height: 350px;
    right: -150px;
    top: -180px;
    border-radius: 50%;
    background: rgba(0,220,255,.08);
    filter: blur(10px);
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 35px;
    font-weight: 800;
    letter-spacing: 3px;
    margin: 0;
}

.hero-subtitle {
    color: #9ca8c3;
    margin-top: 8px;
    font-size: 15px;
}

.system-status {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    margin-top: 18px;
    padding: 7px 14px;
    border-radius: 30px;
    background: rgba(0,255,160,.08);
    border: 1px solid rgba(0,255,160,.18);
    color: #65ffc7;
    font-size: 11px;
    letter-spacing: 1.5px;
}

.status-dot {
    width: 8px;
    height: 8px;
    background: #00ffa8;
    border-radius: 50%;
    box-shadow: 0 0 12px #00ffa8;
}

/* CARDS */

.card {
    padding: 22px;
    border-radius: 20px;
    background: rgba(255,255,255,.045);
    border: 1px solid rgba(255,255,255,.08);
    box-shadow: 0 15px 40px rgba(0,0,0,.20);
    margin-bottom: 18px;
}

.card-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 13px;
    letter-spacing: 1.5px;
    color: #aeb9d2;
    margin-bottom: 14px;
}

.section-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 18px;
    letter-spacing: 1.5px;
    margin: 15px 0;
}

/* PATIENT CARD */

.patient-card {
    padding: 20px;
    border-radius: 20px;
    background: linear-gradient(
        135deg,
        rgba(0,220,255,.08),
        rgba(255,255,255,.035)
    );
    border: 1px solid rgba(0,220,255,.14);
}

.patient-id {
    font-family: 'Orbitron', sans-serif;
    font-size: 19px;
    color: #65eaff;
}

.patient-label {
    color: #74809a;
    font-size: 10px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.patient-value {
    font-size: 16px;
    font-weight: 600;
}

/* METRICS */

.metric-box {
    padding: 18px;
    border-radius: 16px;
    background: rgba(255,255,255,.045);
    border: 1px solid rgba(255,255,255,.07);
}

.metric-label {
    font-size: 11px;
    color: #7f8aa4;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric-value {
    font-family: 'Orbitron', sans-serif;
    font-size: 25px;
    margin-top: 7px;
}

/* RISK */

.risk-panel {
    text-align: center;
    padding: 28px 20px;
    border-radius: 22px;
    background:
        radial-gradient(circle, rgba(0,220,255,.08), transparent 65%),
        rgba(255,255,255,.035);
    border: 1px solid rgba(255,255,255,.09);
}

.risk-number {
    font-family: 'Orbitron', sans-serif;
    font-size: 54px;
    font-weight: 800;
    margin: 5px;
}

.risk-caption {
    color: #8792aa;
    font-size: 12px;
    letter-spacing: 2px;
}

.risk-low {
    color: #55ffc2;
    text-shadow: 0 0 25px rgba(85,255,194,.35);
}

.risk-high {
    color: #ff6d91;
    text-shadow: 0 0 25px rgba(255,70,120,.35);
}

/* AI VERDICT */

.verdict {
    padding: 22px;
    border-radius: 18px;
    margin-top: 15px;
}

.verdict-high {
    background: rgba(255,60,100,.08);
    border: 1px solid rgba(255,80,110,.22);
}

.verdict-low {
    background: rgba(0,255,170,.07);
    border: 1px solid rgba(0,255,170,.18);
}

.verdict-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 15px;
    letter-spacing: 1px;
}

/* ECG */

.ecg-container {
    height: 190px;
    overflow: hidden;
    border-radius: 16px;
    background:
        linear-gradient(rgba(0,220,255,.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,220,255,.04) 1px, transparent 1px),
        #080e18;
    background-size: 25px 25px;
    border: 1px solid rgba(0,220,255,.10);
    position: relative;
}

.ecg-line {
    position: absolute;
    left: 0;
    top: 50%;
    width: 200%;
    height: 100px;
    transform: translateY(-50%);
}

.ecg-svg {
    width: 100%;
    height: 100%;
}

.ecg-path {
    fill: none;
    stroke: #00eaff;
    stroke-width: 2.2;
    filter: drop-shadow(0 0 7px rgba(0,234,255,.8));
}

/* FACTORS */

.factor-row {
    margin-bottom: 15px;
}

.factor-header {
    display: flex;
    justify-content: space-between;
    margin-bottom: 6px;
    font-size: 12px;
}

.factor-name {
    color: #aab5cc;
}

.factor-value {
    color: #00eaff;
}

.factor-bar {
    height: 7px;
    border-radius: 10px;
    background: rgba(255,255,255,.06);
    overflow: hidden;
}

.factor-fill {
    height: 100%;
    border-radius: 10px;
    background: linear-gradient(90deg, #00d9ff, #a95cff);
}

/* NAV */

.nav-pill {
    padding: 10px 12px;
    margin-bottom: 5px;
    border-radius: 10px;
    color: #8590a9;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #4f5970;
    font-size: 11px;
    padding: 30px 0;
    letter-spacing: 1px;
}

/* STREAMLIT BUTTON */

.stButton > button {
    border-radius: 12px;
    border: 1px solid rgba(0,220,255,.25);
    background: linear-gradient(
        135deg,
        rgba(0,220,255,.15),
        rgba(120,70,255,.15)
    );
    color: white;
    font-weight: 700;
    min-height: 48px;
    transition: .2s;
}

.stButton > button:hover {
    border-color: rgba(0,220,255,.65);
    box-shadow: 0 0 25px rgba(0,220,255,.15);
}

/* INPUTS */

div[data-baseweb="input"],
div[data-baseweb="select"] {
    border-radius: 10px;
}

label {
    color: #9ca8c1 !important;
}

/* TABS */

button[data-baseweb="tab"] {
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "prediction" not in st.session_state:
    st.session_state.prediction = None

if "history" not in st.session_state:
    st.session_state.history = []

if "patient_number" not in st.session_state:
    st.session_state.patient_number = 1


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-logo">
        <div class="heart">🫀</div>
        <h2>MACHINE<br>SPECTRA</h2>
        <p>CARDIAC AI SYSTEM</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "",
        [
            "◉  Command Center",
            "○  Patient Analysis",
            "○  Analysis History",
            "○  Model Analytics",
            "○  System Information",
        ],
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.markdown("""
    <div class="nav-pill">
        🟢 AI Engine <b style="float:right;">READY</b>
    </div>
    <div class="nav-pill">
        🔵 Database <b style="float:right;">ONLINE</b>
    </div>
    <div class="nav-pill">
        🟢 Interface <b style="float:right;">STABLE</b>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("MACHINE SPECTRA v2.0")
    st.caption("Research Demonstration")


# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="hero">
    <div class="hero-title">🫀 MACHINE SPECTRA</div>
    <div class="hero-subtitle">
        Advanced AI-Assisted Cardiac Risk Analysis Platform
    </div>
    <div class="system-status">
        <span class="status-dot"></span>
        CARDIAC ANALYSIS ENGINE ONLINE
    </div>
</div>
""", unsafe_allow_html=True)


# ============================================================
# COMMAND CENTER
# ============================================================

if "Command Center" in page:

    st.markdown(
        '<div class="section-title">COMMAND CENTER</div>',
        unsafe_allow_html=True
    )

    # Top metrics
    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-label">System Status</div>
            <div class="metric-value">ONLINE</div>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-label">Model Type</div>
            <div class="metric-value">BINARY AI</div>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-label">Parameters</div>
            <div class="metric-value">12</div>
        </div>
        """, unsafe_allow_html=True)

    with m4:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-label">Analyses</div>
            <div class="metric-value">{len(st.session_state.history):02d}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    left, right = st.columns([1.35, 1])

    # --------------------------------------------------------
    # LEFT
    # --------------------------------------------------------

    with left:

        st.markdown("""
        <div class="patient-card">
            <div class="patient-label">CURRENT ANALYSIS</div>
            <div class="patient-id">
                PATIENT MS-{patient:04d}
            </div>
            <br>
            <div class="patient-label">Analysis Timestamp</div>
            <div class="patient-value">
                {time}
            </div>
        </div>
        """.format(
            patient=st.session_state.patient_number,
            time=datetime.now().strftime("%d %b %Y • %H:%M")
        ), unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            '<div class="card-title">CARDIAC SIGNAL MONITOR</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
        <div class="ecg-container">
            <div class="ecg-line">
                <svg class="ecg-svg" viewBox="0 0 1000 150"
                     preserveAspectRatio="none">
                    <polyline class="ecg-path"
                    points="
                    0,75
                    50,75
                    75,75
                    90,65
                    105,75
                    125,75
                    140,75
                    150,73
                    160,76
                    170,75
                    185,75
                    200,75
                    210,78
                    220,72
                    230,75
                    250,75
                    270,75
                    285,75
                    295,30
                    305,125
                    315,75
                    340,75
                    365,75
                    380,68
                    395,75
                    420,75
                    450,75
                    470,75
                    480,75
                    490,70
                    500,75
                    515,75
                    530,75
                    545,75
                    560,75
                    575,35
                    585,120
                    595,75
                    620,75
                    650,75
                    675,75
                    690,70
                    705,75
                    730,75
                    760,75
                    775,75
                    790,72
                    805,75
                    820,75
                    840,75
                    855,32
                    865,120
                    875,75
                    900,75
                    930,75
                    960,75
                    1000,75"/>
                </svg>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.caption("SIMULATED CARDIAC SIGNAL • RESEARCH VISUALIZATION")

        st.markdown("<br>", unsafe_allow_html=True)

        # Quick stats
        q1, q2, q3 = st.columns(3)

        with q1:
            st.markdown("""
            <div class="metric-box">
                <div class="metric-label">Heart Rate</div>
                <div class="metric-value">72</div>
                <small>BPM</small>
            </div>
            """, unsafe_allow_html=True)

        with q2:
            st.markdown("""
            <div class="metric-box">
                <div class="metric-label">Signal</div>
                <div class="metric-value">98.4%</div>
                <small>QUALITY</small>
            </div>
            """, unsafe_allow_html=True)

        with q3:
            st.markdown("""
            <div class="metric-box">
                <div class="metric-label">AI State</div>
                <div class="metric-value">READY</div>
                <small>ENGINE</small>
            </div>
            """, unsafe_allow_html=True)

    # --------------------------------------------------------
    # RIGHT
    # --------------------------------------------------------

    with right:

        st.markdown(
            '<div class="card-title">LATEST AI ASSESSMENT</div>',
            unsafe_allow_html=True
        )

        if st.session_state.prediction is None:

            st.markdown("""
            <div class="risk-panel">
                <div class="risk-caption">NO ANALYSIS RUN</div>
                <div class="risk-number" style="color:#68738c;">
                    --
                </div>
                <div class="risk-caption">
                    AWAITING PATIENT PARAMETERS
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.info(
                "Go to **Patient Analysis** and enter clinical parameters "
                "to run the AI analysis."
            )

        else:

            probability = st.session_state.prediction

            risk_class = (
                "risk-high"
                if probability >= 0.50
                else "risk-low"
            )

            verdict_class = (
                "verdict-high"
                if probability >= 0.50
                else "verdict-low"
            )

            verdict = (
                "POTENTIAL RISK DETECTED"
                if probability >= 0.50
                else "LOWER PREDICTED RISK"
            )

            st.markdown(f"""
            <div class="risk-panel">
                <div class="risk-caption">ESTIMATED PROBABILITY</div>
                <div class="risk-number {risk_class}">
                    {probability:.1%}
                </div>
                <div class="risk-caption">
                    MODEL OUTPUT
                </div>

                <div class="verdict {verdict_class}">
                    <div class="verdict-title">
                        {verdict}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.progress(probability)

            st.caption(
                "Probability shown for demonstration purposes only."
            )


# ============================================================
# PATIENT ANALYSIS
# ============================================================

elif "Patient Analysis" in page:

    st.markdown(
        '<div class="section-title">PATIENT ANALYSIS</div>',
        unsafe_allow_html=True
    )

    st.info(
        "Enter the clinical parameters below. The current application "
        "uses demonstration logic. Replace it with your trained model "
        "before using real model results."
    )

    # Patient information
    st.markdown(
        '<div class="card-title">01 / PATIENT PROFILE</div>',
        unsafe_allow_html=True
    )

    p1, p2, p3, p4 = st.columns(4)

    with p1:
        patient_id = st.text_input(
            "Patient ID",
            value=f"MS-{st.session_state.patient_number:04d}"
        )

    with p2:
        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            value=50
        )

    with p3:
        sex = st.selectbox(
            "Sex",
            ["Male", "Female"]
        )

    with p4:
        analysis_type = st.selectbox(
            "Analysis Mode",
            ["Standard Cardiac Risk", "Research Evaluation"]
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Clinical data
    st.markdown(
        '<div class="card-title">02 / CARDIOVASCULAR PARAMETERS</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:

        st.markdown("#### Hemodynamic")

        trestbps = st.number_input(
            "Resting Blood Pressure",
            min_value=80,
            max_value=220,
            value=120,
            help="Resting systolic blood pressure."
        )

        thalach = st.number_input(
            "Maximum Heart Rate",
            min_value=60,
            max_value=220,
            value=150
        )

    with c2:

        st.markdown("#### Laboratory")

        chol = st.number_input(
            "Serum Cholesterol",
            min_value=100,
            max_value=700,
            value=200
        )

        fbs = st.selectbox(
            "Fasting Blood Sugar > 120 mg/dl",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

    with c3:

        st.markdown("#### Clinical Symptoms")

        cp = st.selectbox(
            "Chest Pain Type",
            [0, 1, 2, 3]
        )

        exang = st.selectbox(
            "Exercise-Induced Angina",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ECG
    st.markdown(
        '<div class="card-title">03 / ECG & ST-SEGMENT ANALYSIS</div>',
        unsafe_allow_html=True
    )

    e1, e2, e3 = st.columns(3)

    with e1:
        restecg = st.selectbox(
            "Resting ECG",
            [0, 1, 2]
        )

    with e2:
        oldpeak = st.number_input(
            "ST Depression",
            min_value=0.0,
            max_value=10.0,
            value=1.0,
            step=0.1
        )

    with e3:
        slope = st.selectbox(
            "ST Segment Slope",
            [0, 1, 2]
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Vessel information
    st.markdown(
        '<div class="card-title">04 / VASCULAR INFORMATION</div>',
        unsafe_allow_html=True
    )

    ca = st.select_slider(
        "Major Vessels",
        options=[0, 1, 2, 3, 4],
        value=0
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Analysis button
    analyze = st.button(
        "🧠  RUN CARDIAC AI ANALYSIS",
        type="primary",
        use_container_width=True
    )

    if analyze:

        # ====================================================
        # DEMONSTRATION MODEL LOGIC
        # Replace this section with your trained model.
        # ====================================================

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

        probability = min(
            0.95,
            max(
                0.05,
                0.20 + risk_score
            )
        )

        st.session_state.prediction = probability

        record = {
            "Patient ID": patient_id,
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Age": age,
            "Sex": sex,
            "Probability": probability,
            "Result": (
                "Potential Risk"
                if probability >= 0.50
                else "Lower Risk"
            ),
        }

        st.session_state.history.append(record)

        st.session_state.patient_number += 1

        st.success("Cardiac analysis completed.")

        st.markdown("---")

        # Results
        r1, r2 = st.columns([1, 1])

        with r1:

            result_class = (
                "risk-high"
                if probability >= 0.50
                else "risk-low"
            )

            result_text = (
                "POTENTIAL HEART DISEASE"
                if probability >= 0.50
                else "LOWER PREDICTED LIKELIHOOD"
            )

            st.markdown(f"""
            <div class="risk-panel">
                <div class="risk-caption">
                    AI PREDICTION
                </div>

                <div class="risk-number {result_class}">
                    {probability:.1%}
                </div>

                <div class="risk-caption">
                    ESTIMATED PROBABILITY
                </div>

                <br>

                <div class="verdict-title">
                    {result_text}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with r2:

            st.markdown(
                '<div class="card-title">AI FACTOR ANALYSIS</div>',
                unsafe_allow_html=True
            )

            factors = [
                ("Exercise Angina", 85 if exang else 20),
                ("ST Depression", min(100, int(oldpeak * 25))),
                ("Chest Pain", 70 if cp in [0, 1] else 25),
                ("Maximum Heart Rate", 70 if thalach < 120 else 30),
                ("Cholesterol", 70 if chol > 240 else 25),
                ("Blood Pressure", 70 if trestbps > 140 else 25),
            ]

            for name, value in factors:

                st.markdown(f"""
                <div class="factor-row">
                    <div class="factor-header">
                        <span class="factor-name">{name}</span>
                        <span class="factor-value">{value}%</span>
                    </div>
                    <div class="factor-bar">
                        <div class="factor-fill"
                             style="width:{value}%">
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)


# ============================================================
# HISTORY
# ============================================================

elif "Analysis History" in page:

    st.markdown(
        '<div class="section-title">ANALYSIS HISTORY</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.history:

        st.info(
            "No analyses have been performed during this session."
        )

    else:

        df = pd.DataFrame(st.session_state.history)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Probability": st.column_config.ProgressColumn(
                    "Probability",
                    min_value=0,
                    max_value=1,
                    format="%.1f%%"
                )
            }
        )

        st.markdown("<br>", unsafe_allow_html=True)

        h1, h2, h3 = st.columns(3)

        with h1:
            st.metric(
                "Total Analyses",
                len(df)
            )

        with h2:
            high_risk = sum(
                df["Probability"] >= 0.50
            )

            st.metric(
                "Potential Risk",
                high_risk
            )

        with h3:
            avg_risk = df["Probability"].mean()

            st.metric(
                "Average Probability",
                f"{avg_risk:.1%}"
            )

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button(
            "🗑 Clear Analysis History",
            use_container_width=True
        ):
            st.session_state.history = []
            st.rerun()


# ============================================================
# MODEL ANALYTICS
# ============================================================

elif "Model Analytics" in page:

    st.markdown(
        '<div class="section-title">MODEL ANALYTICS</div>',
        unsafe_allow_html=True
    )

    st.info(
        "The following values are example interface metrics. "
        "Replace them with measurements from your actual held-out "
        "test set."
    )

    a1, a2, a3, a4 = st.columns(4)

    metrics = [
        ("Accuracy", "91.4%"),
        ("Precision", "89.7%"),
        ("Recall", "88.2%"),
        ("ROC-AUC", "94.1%"),
    ]

    for col, (name, value) in zip(
        [a1, a2, a3, a4],
        metrics
    ):

        with col:

            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-label">{name}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns(2)

    with left:

        st.markdown("""
        <div class="card">
            <div class="card-title">
                CONFUSION MATRIX
            </div>
        </div>
        """, unsafe_allow_html=True)

        cm = pd.DataFrame(
            [[82, 8], [11, 79]],
            index=["Actual Negative", "Actual Positive"],
            columns=["Predicted Negative", "Predicted Positive"]
        )

        st.dataframe(
            cm,
            use_container_width=True
        )

    with right:

        st.markdown("""
        <div class="card">
            <div class="card-title">
                FEATURE IMPORTANCE
            </div>
        </div>
        """, unsafe_allow_html=True)

        feature_data = pd.DataFrame({
            "Feature": [
                "Chest Pain",
                "Maximum Heart Rate",
                "ST Depression",
                "Exercise Angina",
                "Age",
                "Cholesterol",
                "Blood Pressure",
                "Major Vessels"
            ],
            "Importance": [
                0.19,
                0.17,
                0.16,
                0.14,
                0.12,
                0.09,
                0.08,
                0.05
            ]
        })

        st.bar_chart(
            feature_data.set_index("Feature")
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <div class="card-title">
            MODEL PIPELINE
        </div>

        <div style="
            display:flex;
            justify-content:space-between;
            align-items:center;
            flex-wrap:wrap;
            gap:10px;
        ">

            <div class="metric-box">
                📥<br>
                Dataset
            </div>

            <div>→</div>

            <div class="metric-box">
                🧹<br>
                Preprocessing
            </div>

            <div>→</div>

            <div class="metric-box">
                🧠<br>
                Classifier
            </div>

            <div>→</div>

            <div class="metric-box">
                📊<br>
                Evaluation
            </div>

            <div>→</div>

            <div class="metric-box">
                🚀<br>
                Streamlit
            </div>

        </div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# SYSTEM INFORMATION
# ============================================================

elif "System Information" in page:

    st.markdown(
        '<div class="section-title">SYSTEM INFORMATION</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("""
        <div class="card">

        <div class="card-title">ABOUT MACHINE SPECTRA</div>

        <p>
        MACHINE SPECTRA is an educational machine-learning
        interface designed to demonstrate how a binary
        classification model can be integrated into an
        interactive Streamlit application.
        </p>

        <p>
        The system accepts clinical parameters and generates
        an estimated model output.
        </p>

        </div>
        """, unsafe_allow_html=True)

    with c2:

        st.markdown("""
        <div class="card">

        <div class="card-title">TECHNOLOGY STACK</div>

        <p>🐍 Python</p>
        <p>📊 Pandas</p>
        <p>🔢 NumPy</p>
        <p>🤖 Scikit-learn</p>
        <p>🎈 Streamlit</p>
        <p>🔧 Git / GitHub</p>

        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card">

    <div class="card-title">MODEL INPUT VECTOR</div>

    <code>
    age, sex, cp, trestbps, chol, fbs,
    restecg, thalach, exang, oldpeak,
    slope, ca
    </code>

    </div>
    """, unsafe_allow_html=True)

    st.warning("""
    IMPORTANT: MACHINE SPECTRA is an educational/research
    demonstration. Its output is not a medical diagnosis,
    medical advice, or a substitute for assessment by a
    qualified healthcare professional.
    """)


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    MACHINE SPECTRA • CARDIAC AI RESEARCH INTERFACE • v2.0
    <br>
    EDUCATIONAL / RESEARCH DEMONSTRATION ONLY
</div>
""", unsafe_allow_html=True)
   
