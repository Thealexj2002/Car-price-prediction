from fastapi import FastAPI
from backend.schemas import CarDetails
from backend.predictor import predict_car_price

app=FastAPI(title="Car Price prediction App",description="Api to predict used car selling price",
            version="1.0")
@app.get("/")
def home():
    return {"message:","welcome to our car price prediction API"}

@app.post("/predict")
def predict(car: CarDetails):

    car_data = car.model_dump()

    price = predict_car_price(car_data)

    return {
        "predicted_price_lakhs": price,
        "predicted_price_rupees": round(price * 100000, 2)
    }
@app.get("/about")
def about():
    return{
        "Project":"Car price prediction",
        "algorithm":"Machine Learning",
        "Purpose":"Predict the price for used car"
    }
@app.get("/features")
def features():
    return {
        "features": ["Year",
            "Present_Price",
            "Kms_Driven",
            "Fuel_Type",
            "Seller_Type",
            "Transmission",
            "Owner"
        ]
    }