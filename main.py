import streamlit as st
import pandas as pd
import pickle

# ============================== Page Config ==============================
st.set_page_config(
    page_title="BMW Price Predictor",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================== Custom CSS ==============================
st.markdown("""
<style>
    /* General */
    .main {
        background-color: #0e1117;
    }
    h1, h2, h3 {
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 700;
    }
    /* Title block */
    .title-container {
        background: linear-gradient(135deg, #1c1f26 0%, #2b2f3a 100%);
        padding: 1.8rem 2rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        border: 1px solid #3a3f4b;
    }
    .title-container h1 {
        color: #ffffff;
        margin-bottom: 0.2rem;
    }
    .title-container p {
        color: #9aa0ab;
        font-size: 0.95rem;
        margin: 0;
    }
    /* Section cards */
    .section-card {
        background-color: #1c1f26;
        padding: 1.5rem;
        border-radius: 14px;
        border: 1px solid #2e333d;
        margin-bottom: 1.2rem;
    }
    .section-title {
        color: #4f9dff;
        font-size: 1.05rem;
        font-weight: 600;
        margin-bottom: 0.8rem;
    }
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #14161b;
        border-right: 1px solid #2e333d;
    }
    /* Buttons */
    div.stButton > button {
        background: linear-gradient(135deg, #4f9dff 0%, #2f6fd1 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        width: 100%;
        transition: all 0.2s ease-in-out;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 14px rgba(79, 157, 255, 0.35);
    }
    /* Result box */
    .result-box {
        background: linear-gradient(135deg, #103a25 0%, #1c5a3a 100%);
        border: 1px solid #2fa86b;
        border-radius: 14px;
        padding: 1.6rem;
        text-align: center;
        margin-top: 1rem;
    }
    .result-box h2 {
        color: #4ee08a;
        margin: 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================== Load Model ==============================
df = pickle.load(open("BMW_Used_Car_Price_Prediction.pkl", "rb"))

# ============================== Header ==============================
col_img, col_title = st.columns([1, 4])
with col_img:
    st.image("BMW.png", use_container_width=True)
with col_title:
    st.markdown("""
    <div class="title-container" style="margin-top:0;">
        <h1>BMW Used Car Price Prediction</h1>
        <p>تطبيق ذكي للتنبؤ بأسعار سيارات BMW المستعملة باستخدام نماذج تعلم آلي عالية الدقة</p>
    </div>
    """, unsafe_allow_html=True)

# ============================== Sidebar ==============================
st.sidebar.markdown("## ⚙️ Feature Selecting")
st.sidebar.info("An application for predicting BMW car prices using highly accurate machine learning models.")
st.sidebar.markdown("---")

name_1 = [' 5 Series', ' 6 Series', ' 1 Series', ' 7 Series', ' 2 Series', ' 4 Series',
 ' X3', ' 3 Series', ' X5', ' X4', ' i3', ' X1', ' M4', ' X2', ' X6', ' 8 Series',
 ' Z4', ' X7', ' M5', ' i8', ' M2', ' M3', ' M6', ' Z3']

name_2 = [4, 5, 0, 6, 1, 3, 15, 2, 17, 16, 22, 13, 10, 14, 18, 7, 21, 19, 11, 23, 8, 9, 12, 20]

transmission_1 = ['Automatic', 'Manual', 'Semi-Auto']
transmission_2 = [0, 1, 2]

fuelType_1 = ['Diesel', 'Petrol', 'Hybrid', 'Electric', 'Other']
fuelType_2 = [0, 4, 2, 1, 3]

finally_name = dict(zip(name_1, name_2))
finally_transmission = dict(zip(transmission_1, transmission_2))
finally_fuelType = dict(zip(fuelType_1, fuelType_2))

st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">🚘 Car Identity</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
with c1:
    model_name = st.selectbox("Car Model Name", name_1)
with c2:
    model_transmission = st.selectbox("Transmission", transmission_1)
with c3:
    model_fultype = st.selectbox("Fuel Type", fuelType_1)

st.markdown('</div>', unsafe_allow_html=True)

name = finally_name[model_name]
transmission = finally_transmission[model_transmission]
fuelType = finally_fuelType[model_fultype]

st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">📊 Technical Specifications</div>', unsafe_allow_html=True)

c4, c5, c6, c7 = st.columns(4)
with c4:
    Year = st.number_input("Year", step=1)
with c5:
    Mileage = st.number_input("Mileage", step=1.0)
with c6:
    Tax = st.number_input("Tax", step=1.0)
with c7:
    Mpg = st.number_input("Mpg", step=0.1)

c8, c9, c10 = st.columns(3)
with c8:
    EngineSize = st.number_input("Engine Size", step=0.1)
with c9:
    Car_age = st.number_input("Car Age", step=1.0)
with c10:
    tax_per_mpg = st.number_input("Tax per mile per gallon", step=0.1)

st.markdown('</div>', unsafe_allow_html=True)

new_pre = pd.DataFrame({
    "model": name,
    "transmission": transmission,
    "fuelType": fuelType,
    "year": Year,
    "mileage": Mileage,
    "tax": Tax,
    "mpg": Mpg,
    "engineSize": EngineSize,
    "car_age": Car_age,
    "tax_per_mpg": tax_per_mpg
}, index=[0])

st.sidebar.markdown("### 🔮 Prediction")
button = st.sidebar.button("Click to predict the price")

if button:
    price = df.predict(new_pre)
    st.markdown(f"""
    <div class="result-box">
        <p style="color:#9aa0ab; margin-bottom:0.3rem;">Estimated Price</p>
        <h2>£ {price[0]:,.2f}</h2>
    </div>
    """, unsafe_allow_html=True)
