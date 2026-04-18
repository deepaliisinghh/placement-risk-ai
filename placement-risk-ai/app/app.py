import streamlit as st
import sys
import os

sys.path.append(os.path.abspath("../model"))

from predict import predict_student, recommend, explain_risk

st.title("🎓 AI Placement Risk Predictor")

cgpa = st.slider("CGPA", 5.0, 10.0, 7.0)
internships = st.slider("Internships", 0, 5, 1)
skills = st.slider("Skills Score", 1, 10, 5)
tier = st.selectbox("Institute Tier", [1, 2, 3])
demand = st.slider("Market Demand", 1, 10, 5)

if st.button("Predict"):

    prob_3m, prob_6m, prob_12m, salary, risk = predict_student(
        cgpa, internships, skills, tier, demand
    )

    st.subheader("📊 Placement Probability")
    st.write(f"Within 3 months: {round(prob_3m*100,2)}%")
    st.write(f"Within 6 months: {round(prob_6m*100,2)}%")
    st.write(f"Within 12 months: {round(prob_12m*100,2)}%")

    st.subheader("💰 Salary Prediction")
    st.write(f"Expected Salary: ₹{int(salary)}")

    st.subheader("⚠ Risk Level")
    st.write(risk)

    st.subheader("💡 Recommendations")
    recs = recommend(cgpa, internships, skills, demand)
    
    for r in recs:
        st.write("✔", r)
        
        st.subheader("🧠 AI Explanation")

explanation = explain_risk(cgpa, internships, skills, demand, tier)
st.write(explanation)