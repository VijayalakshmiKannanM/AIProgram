import streamlit as st
import plotly.graph_objects as go

# --- Page configuration ---
st.set_page_config(
    page_title="BMI Calculator & Fitness Tips 🏋",
    page_icon="💪",
    layout="centered",
    initial_sidebar_state="expanded"
)

# --- Animated gradient background & custom CSS ---
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');

    body {
        font-family: 'Roboto', sans-serif;
        margin: 0;
        padding: 0;
        background: linear-gradient(270deg, #ff9a9e, #fad0c4, #fbc2eb, #a1c4fd, #c2e9fb);
        background-size: 1000% 1000%;
        animation: GradientBG 15s ease infinite;
        color: white;
    }

    @keyframes GradientBG {
        0%{background-position:0% 50%}
        50%{background-position:100% 50%}
        100%{background-position:0% 50%}
    }

    .stButton>button {
        background-color: #ff4b2b;
        color: white;
        font-size: 18px;
        border-radius: 12px;
        padding: 10px 24px;
        font-weight: bold;
    }

    .stButton>button:hover {
        background-color: #ff416c;
        color: white;
    }

    .stTextInput>div>input {
        border-radius: 10px;
        padding: 10px;
        font-size: 16px;
        border: none;
    }

    h1, h2 {
        text-align: center;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# --- Title ---
st.title("BMI Calculator & Fitness Tips 🏋")
st.write("Enter your height and weight to calculate your BMI and get personalized fitness tips!")

# --- Inputs ---
height = st.number_input("Height (cm)", min_value=50.0, max_value=300.0, value=170.0, step=0.1)
weight = st.number_input("Weight (kg)", min_value=10.0, max_value=500.0, value=70.0, step=0.1)

# --- BMI Calculation ---
if st.button("Calculate BMI"):
    bmi = weight / ((height / 100) ** 2)
    bmi = round(bmi, 2)

    # BMI Category & Colors
    if bmi < 18.5:
        category = "Underweight 🥺"
        color = "#FFA500"
        tips = [
            "Include more protein-rich foods in your diet 🍗🥚",
            "Try strength training to build muscle 💪",
            "Eat frequent, nutrient-dense meals 🥗🍌"
        ]
    elif 18.5 <= bmi < 24.9:
        category = "Normal 😎"
        color = "#4CAF50"
        tips = [
            "Maintain your healthy diet 🥗",
            "Keep up regular exercise 🏃‍♀️🏋️",
            "Stay hydrated and get enough sleep 💧😴"
        ]
    elif 25 <= bmi < 29.9:
        category = "Overweight 😐"
        color = "#FF5722"
        tips = [
            "Incorporate cardio exercises daily 🏃‍♂️🚴",
            "Reduce processed and high-sugar foods 🍟🍰",
            "Include more vegetables and lean protein 🥦🍗"
        ]
    else:
        category = "Obese 😱"
        color = "#F44336"
        tips = [
            "Consult a healthcare professional 🩺",
            "Start with light exercises like walking 🚶‍♀️",
            "Focus on a balanced, low-calorie diet 🥗"
        ]

    # --- Display BMI ---
    st.markdown(f"<h2 style='color:{color};'>Your BMI: {bmi} - {category}</h2>", unsafe_allow_html=True)

    # --- BMI Gauge ---
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=bmi,
        title={'text': "BMI Gauge", 'font': {'size': 24}},
        gauge={
            'axis': {'range': [10, 40], 'tickwidth': 2, 'tickcolor': "white"},
            'bar': {'color': color},
            'bgcolor': "rgba(0,0,0,0)",
            'borderwidth': 2,
            'bordercolor': "white",
            'steps': [
                {'range': [10, 18.5], 'color': "#FFA500"},
                {'range': [18.5, 24.9], 'color': "#4CAF50"},
                {'range': [25, 29.9], 'color': "#FF5722"},
                {'range': [30, 40], 'color': "#F44336"}
            ],
        }
    ))

    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',
                      font={'color': "white", 'family': "Roboto"},
                      margin=dict(t=0, b=0, l=0, r=0))

    st.plotly_chart(fig, use_container_width=True)

    # --- Fitness Tips ---
    st.markdown("<h3 style='text-align:center;'>💡 Fitness Tips for You:</h3>", unsafe_allow_html=True)
    for tip in tips:
        st.markdown(f"- {tip}")

    # Fun effect for Normal BMI
    if category == "Normal 😎":
        st.balloons()

# --- Footer ---
st.markdown("<p style='text-align:center;color:white;'>Stay Healthy & Keep Smiling! 💪</p>", unsafe_allow_html=True)
