print("components.py loaded")
import streamlit as st

def metric_card(title, value, emoji):
    st.markdown(
        f"""
        <div class="metric-card">
            <h4>{emoji} {title}</h4>
            <h2>{value}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )