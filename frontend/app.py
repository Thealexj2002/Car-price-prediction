import streamlit as st
import requests
from pathlib import Path

API_URL = "http://127.0.0.1:8000/predict"
IMAGE_DIR = Path(__file__).resolve().parent / "images"

st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Used Car Price Prediction")
st.write("Enter your car details to predict its selling price.")

st.header("Car Details")

year = st.number_input("Manufacturing Year", min_value=2000, max_value=2026, value=2018)
present_price = st.number_input("Present Price (Lakhs)", min_value=0.1, value=8.0)
kms_driven = st.number_input("Kilometres Driven", min_value=0, value=40000)

fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
seller_type = st.selectbox("Seller Type", ["Dealer", "Individual"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
owner = st.selectbox("Previous Owners", [0, 1, 2, 3])

if st.button("Predict Car Price"):

    car_data = {
        "Year": year,
        "Present_Price": present_price,
        "Kms_Driven": kms_driven,
        "Fuel_Type": fuel_type,
        "Seller_Type": seller_type,
        "Transmission": transmission,
        "Owner": owner
    }

    try:
        response = requests.post(API_URL, json=car_data, timeout=15)
        response.raise_for_status()
        result = response.json()

        st.success("Prediction completed!")

        st.metric(
            "Predicted Selling Price",
            f"₹{result['predicted_price_rupees']:,.2f}"
        )

        st.write(
            f"Price in Lakhs: {result['predicted_price_lakhs']:.2f}"
        )

    except requests.exceptions.RequestException as e:
        st.error(f"API connection error: {e}")

st.divider()

st.header("📊 Car Data Analysis")

graphs = {
    "Car Price Distribution": "price_distribution.png",
    "Fuel Type Analysis": "fuel_analysis.png",
    "Year Analysis": "year_analysis.png",
    "Kilometres Driven Analysis": "kms_analysis.png",
    "Feature Correlation": "correlation_analysis.png"
}

for title, filename in graphs.items():
    st.subheader(title)
    image_path = IMAGE_DIR / filename

    if image_path.exists():
        st.image(str(image_path), use_container_width=True)
    else:
        st.warning(f"{filename} not found. Run visualization.py first.")
