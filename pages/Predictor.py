import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

from utils.charts import probability_gauge
from utils.components import metric_card
from utils.insights import generate_insights

st.set_page_config(
    page_title="Career Assessment",
    page_icon="👣",
    layout="wide"
)

# -----------------------------
# Load CSS
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

with open(BASE_DIR / "assets" / "style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# -----------------------------
# Load Model
# -----------------------------

model = joblib.load(BASE_DIR / "models" / "placement_model.pkl")
scaler = joblib.load(BASE_DIR / "models" / "scaler.pkl")

# -----------------------------
# Hero
# -----------------------------

st.markdown(
"""
<h1 class='hero-title'>Career Assessment</h1>
<p class='hero-subtitle'>
Take the Right Steps into Your Future.
</p>
""",
unsafe_allow_html=True
)

st.divider()

# -----------------------------
# Inputs
# -----------------------------

left,right = st.columns([1,1])

with left:

    st.subheader("Academic Profile")

    cgpa = st.slider("CGPA",0.0,10.0,8.0,0.1)

    internships = st.number_input("Internships",0,10,1)

    projects = st.number_input("Projects",0,20,2)

    certifications = st.number_input("Certifications",0,20,2)

    aptitude = st.slider("Aptitude Score",0,100,70)

    softskills = st.slider("Soft Skills",1,10,7)

    extracurricular = st.selectbox(
        "Extracurricular Activities",
        ["Yes","No"]
    )

    placement_training = st.selectbox(
        "Placement Training",
        ["Yes","No"]
    )

    ssc = st.slider("10th Marks",0,100,85)

    hsc = st.slider("12th Marks",0,100,82)

    predict = st.button("🚀 Analyze Career", use_container_width=True)

# -----------------------------
# Prediction
# -----------------------------

with right:

    st.subheader("Assessment")

    if predict:

        df = pd.DataFrame([{

            "CGPA":cgpa,

            "Internships":internships,

            "Projects":projects,

            "Certifications":certifications,

            "AptitudeTestScore":aptitude,

            "SoftSkillsRating":softskills,

            "ExtracurricularActivities":1 if extracurricular=="Yes" else 0,

            "PlacementTraining":1 if placement_training=="Yes" else 0,

            "SSC_Marks":ssc,

            "HSC_Marks":hsc

        }])

        scaled = scaler.transform(df)

        prediction = model.predict(scaled)[0]

        probability = model.predict_proba(scaled)[0][1]*100

        st.plotly_chart(
            probability_gauge(probability),
            use_container_width=True
        )

        if prediction == 1:
            st.success("Likely to be Placed")
        else:
            st.error("Placement Risk Detected")

        strengths, improvements = generate_insights(df.iloc[0])

        col1,col2,col3 = st.columns(3)

        with col1:
            metric_card("CGPA",cgpa,"🎓")

        with col2:
            metric_card("Projects",projects,"💻")

        with col3:
            metric_card("Internships",internships,"🏢")

        st.divider()

        st.subheader("💪 Strengths")

        for s in strengths:
            st.success(s)

        st.subheader("📈 Recommendations")

        for r in improvements:
            st.warning(r)