import streamlit as st
import pandas as pd
import pickle

df = pickle.load(open("BMW_Used_Car_Price_Prediction.pkl", "rb"))

st.set_page_config(
    page_title="BMW Price Predictor",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)
#st.header("BMW Used Car Price Prediction")
st.title("BMW Used Car Price Prediction")
st.image("BMW.png")

st.sidebar.header("Feature Selecting")
st.sidebar.info("An application for predicting BMW car prices using highly accurate machine learning models.")

name_1 = [' 5 Series', ' 6 Series', ' 1 Series', ' 7 Series', ' 2 Series', ' 4 Series',
 ' X3' ,' 3 Series', ' X5', ' X4' ,' i3' ,' X1', ' M4', ' X2', ' X6' ,' 8 Series',
 ' Z4' ,' X7', ' M5', ' i8' ,' M2', ' M3' ,' M6' ,' Z3']

name_2 = [4, 5, 0, 6, 1, 3, 15, 2, 17, 16, 22, 13, 10, 14, 18, 7, 21, 19, 11, 23, 8, 9, 12, 20]

transmission_1 = ['Automatic', 'Manual', 'Semi-Auto']
transmission_2 = [0, 1, 2]

fuelType_1 = ['Diesel', 'Petrol', 'Hybrid', 'Electric','Other']
fuelType_2 = [0, 4, 2, 1,3]

finally_name = dict(zip(name_1,name_2))
finally_transmission = dict(zip(transmission_1,transmission_2))
finally_fuelType = dict(zip(fuelType_1,fuelType_2))

#################################################################################################################

model_name = st.selectbox("Car Model Name",name_1)
model_transmission = st.selectbox("Transmission",transmission_1)
model_fultype = st.selectbox("Fultype",fuelType_1)

name = finally_name[model_name]
transmission = finally_transmission[model_transmission]
fuelType = finally_fuelType[model_fultype]

Year = st.number_input("Year")
Mileage = st.number_input("Mileage")
Tax = st.number_input("Tax")
Mpg = st.number_input("Mpg")
EngineSize = st.number_input("EngineSize")
Car_age = st.number_input("Car Age")
tax_per_mpg = st.number_input("Tax per mile per gallon")

new_pre = pd.DataFrame({
    "model":name,
    "transmission":transmission,
    "fuelType":fuelType,
    "year":Year,	
    "mileage":Mileage,	
    "tax":Tax,	
    "mpg":Mpg,	
    "engineSize":EngineSize,	
    "car_age":Car_age,	
    "tax_per_mpg":tax_per_mpg
},index=[0])

############################################################################################
button = st.sidebar.button("Click to predict the price")

if button:
    price = df.predict(new_pre)
    st.write("Price is : ",price)

