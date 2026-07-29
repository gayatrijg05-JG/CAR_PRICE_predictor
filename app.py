import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open('Usedcarmodel.pkl', 'rb'))
feature_list = pickle.load(open('feature.pkl', 'rb'))


st.title("Used Car Price Predictor")
st.write("Enter the car details below to get an estimated price.")

yr_mfr = st.number_input("Year", 1990, 2026, 2018)
kms_run = st.number_input("Kms Run", 0, value=40000)
total_owners = st.number_input("Total Owners", 1, 10, 1)
broker_quote = st.number_input("Broker Quote", 0, value=300000)

fuel_type = st.selectbox("Fuel Type", ["diesel", "electric", "petrol", "petrol & cng", "petrol & lpg"])
body_type = st.selectbox("Body Type", ["hatchback", "luxury sedan", "luxury suv", "sedan", "suv"])
transmission = st.selectbox("Transmission", ["automatic", "manual"])
make = st.selectbox("Make", ["audi", "bmw", "chevrolet", "datsun", "fiat", "ford", "honda",
    "hyundai", "isuzu", "jaguar", "jeep", "kia", "mahindra", "mahindra renault", "maruti",
    "mercedes benz", "mg", "mitsubishi", "nissan", "opel", "renault", "skoda", "ssangyong",
    "tata", "toyota", "volkswagen", "volvo"])

if st.button("Predict Price"):
    data = dict.fromkeys(feature_list, 0)
    data['yr_mfr'] = yr_mfr
    data['kms_run'] = kms_run
    data['total_owners'] = total_owners
    data['broker_quote'] = broker_quote

    for col in [f"fuel_type_{fuel_type}", f"body_type_{body_type}",
                f"transmission_{transmission}", f"make_{make}"]:
        if col in data:
            data[col] = 1

    df = pd.DataFrame([data])[feature_list]
    price = model.predict(df)[0]
    st.success(f"Estimated Price: ₹{price:,.0f}")