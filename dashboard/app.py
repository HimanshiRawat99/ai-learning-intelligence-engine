import streamlit as st
import requests

st.set_page_config(page_title="AI Learning Intelligence Engine", layout="centered")

st.title("🎓 AI Learning Intelligence Dashboard")
st.write("Predict student dropout risk using engagement & performance data")

# -------------------------
# User Inputs
# -------------------------

total_clicks = st.number_input("Total Clicks (Engagement)", min_value=0.0)
avg_score = st.number_input("Average Score", min_value=0.0, max_value=100.0)
total_assessments = st.number_input("Total Assessments Attempted", min_value=0.0)

# -------------------------
# Predict Button
# -------------------------

if st.button("Predict Dropout Risk"):

    data = {
        "total_clicks": total_clicks,
        "avg_score": avg_score,
        "total_assessments": total_assessments
    }

    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=data)

        if response.status_code == 200:
            result = response.json()

            probability = result["dropout_probability"]
            prediction = result["dropout_prediction"]

            st.subheader("📊 Prediction Result")

            st.write(f"Dropout Probability: **{probability:.2f}**")

            if probability < 0.3:
                st.success("Low Risk ✅")
            elif probability < 0.7:
                st.warning("Medium Risk ⚠")
            else:
                st.error("High Risk 🚨")

        else:
            st.error("Error from backend API")

    except Exception as e:
        st.error("Backend not running. Please start FastAPI server.")