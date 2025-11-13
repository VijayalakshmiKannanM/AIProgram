import streamlit as st

# --- Page setup ---
st.set_page_config(page_title="Neon Calculator", layout="centered")

# --- Hide Streamlit UI ---
st.markdown("""
<style>
#MainMenu, header, footer {visibility: hidden;}

.block-container {
    padding-top: 1rem;
    background: #000;
}

h1 {
    color: #00FFFF;
    text-align: center;
    text-shadow: 0 0 15px #00FFFF;
}

.calculator-box {
    background: rgba(0,0,0,0.8);
    border-radius: 25px;
    padding: 40px 50px;
    box-shadow: 0 0 25px rgba(0,255,255,0.3);
    text-align: center;
}

.stNumberInput label {
    color: #00FFFF;
    font-weight: bold;
}

.stNumberInput input {
    background-color: #111;
    color: #0ff;
    border: 1px solid #00ffff55;
    border-radius: 10px;
}

.neon-btn {
    width: 100%;
    text-align: center;
    font-size: 18px;
    font-weight: 600;
    color: white !important;
    border-radius: 12px;
    padding: 12px 0;
    border: none;
    margin: 8px 0;
    transition: 0.3s ease;
    cursor: pointer;
    letter-spacing: 0.5px;
}

.add {background-color: #00ff99; box-shadow: 0 0 20px #00ff99;}
.sub {background-color: #ff5555; box-shadow: 0 0 20px #ff5555;}
.mul {background-color: #ffcc00; box-shadow: 0 0 20px #ffcc00;}
.div {background-color: #3399ff; box-shadow: 0 0 20px #3399ff;}

.neon-btn:hover {
    transform: scale(1.08);
    filter: brightness(130%);
}

.result-box {
    margin-top: 25px;
    font-size: 24px;
    font-weight: bold;
    text-shadow: 0 0 15px cyan;
    color: #00FFFF;
}
</style>
""", unsafe_allow_html=True)

# --- Calculator UI ---
st.markdown("<div class='calculator-box'>", unsafe_allow_html=True)
st.title("💫 Neon Calculator 💫")

num1 = st.number_input("Enter first number", step=1.0, format="%.2f")
num2 = st.number_input("Enter second number", step=1.0, format="%.2f")

col1, col2, col3, col4 = st.columns(4)

result = None

with col1:
    if st.button("Addition ➕", key="add", use_container_width=True):
        result = num1 + num2

with col2:
    if st.button("Subtraction ➖", key="sub", use_container_width=True):
        result = num1 - num2

with col3:
    if st.button("Multiplication ✖", key="mul", use_container_width=True):
        result = num1 * num2

with col4:
    if st.button("Division ➗", key="div", use_container_width=True):
        if num2 == 0:
            result = "❌ Cannot divide by zero"
        else:
            result = num1 / num2

if result is not None:
    st.markdown(f"<div class='result-box'>✨ Result: {result} ✨</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
