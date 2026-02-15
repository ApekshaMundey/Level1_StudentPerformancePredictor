import streamlit as st
import pickle
import numpy as np

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

# ===============================
# LOAD MODEL
# ===============================
with open("student_score_model.pkl", "rb") as file:
    model = pickle.load(file)

st.markdown("""
    <div style='padding: 40px 0px 20px 0px; text-align: center;'>
        <h1 style='font-size: 60px; margin-bottom: 10px;'>
            🎓 Student Performance Predictor
        </h1>
        <p style='font-size: 20px; color: #A9A9A9;'>
            Estimate final exam performance based on academic and background factors
        </p>
    </div>
""", unsafe_allow_html=True)
st.markdown("---")

# ===============================
# NUMERICAL INPUTS (TEXT STYLE)
# ===============================

st.subheader("📊 Academic Information")

hours_studied = float(st.text_input("Hours Studied (per day)", "5"))
attendance = float(st.text_input("Attendance (%)", "80"))
sleep_hours = float(st.text_input("Sleep Hours (per day)", "7"))
previous_scores = float(st.text_input("Previous Scores", "75"))
tutoring_sessions = float(st.text_input("Tutoring Sessions (per month)", "4"))
physical_activity = float(st.text_input("Physical Activity (hours per week)", "3"))
distance_from_home = float(st.text_input("Distance From Home (km)", "5"))

# ===============================
# ORDINAL INPUTS
# ===============================

st.subheader("🏠 Background Information")

ordinal_map = {"Low": 0, "Medium": 1, "High": 2}

parental_involvement = ordinal_map[
    st.selectbox("Parental Involvement", ["Low", "Medium", "High"])
]

access_to_resources = ordinal_map[
    st.selectbox("Access to Resources", ["Low", "Medium", "High"])
]

motivation_level = ordinal_map[
    st.selectbox("Motivation Level", ["Low", "Medium", "High"])
]

family_income = ordinal_map[
    st.selectbox("Family Income", ["Low", "Medium", "High"])
]

teacher_quality = ordinal_map[
    st.selectbox("Teacher Quality", ["Low", "Medium", "High"])
]

parental_education = ordinal_map[
    st.selectbox("Parental Education Level", ["Low", "Medium", "High"])
]

# ===============================
# BINARY + ONE HOT
# ===============================

extracurricular = 1 if st.selectbox("Extracurricular Activities", ["No", "Yes"]) == "Yes" else 0
internet_access = 1 if st.selectbox("Internet Access", ["No", "Yes"]) == "Yes" else 0
learning_disabilities = 1 if st.selectbox("Learning Disabilities", ["No", "Yes"]) == "Yes" else 0
gender_male = 1 if st.selectbox("Gender", ["Female", "Male"]) == "Male" else 0

school_type = st.selectbox("School Type", ["Private", "Public"])
school_type_public = 1 if school_type == "Public" else 0

peer = st.selectbox("Peer Influence", ["Negative", "Neutral", "Positive"])
peer_neutral = 1 if peer == "Neutral" else 0
peer_positive = 1 if peer == "Positive" else 0

# ===============================
# PREDICTION
# ===============================

hours_studied_week=hours_studied*7 #Converting to week

if st.button("Predict Performance"):

    input_data = np.array([[ 
        hours_studied_week,
        attendance,
        parental_involvement,
        access_to_resources,
        sleep_hours,
        previous_scores,
        motivation_level,
        tutoring_sessions,
        family_income,
        teacher_quality,
        physical_activity,
        parental_education,
        distance_from_home,
        extracurricular,
        internet_access,
        school_type_public,
        peer_neutral,
        peer_positive,
        learning_disabilities,
        gender_male
    ]])

    prediction = model.predict(input_data)[0]

    st.success(f"📈 Predicted Exam Score: {prediction:.2f}")

    if prediction < 50:
        st.warning("Performance Level: Needs Improvement")
    elif prediction < 70:
        st.info("Performance Level: Average")
    elif prediction < 85:
        st.success("Performance Level: Good")
    else:
        st.success("Performance Level: Excellent")

    st.caption("⚠️ Note: This prediction is based on historical trends and is an estimate, not a guarantee.")
