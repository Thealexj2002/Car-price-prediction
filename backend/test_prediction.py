from backend.predictor import predict_car_price
car = {
    "Year": 2018,
    "Present_Price": 8.0,
    "Kms_Driven": 40000,
    "Fuel_Type": "Petrol",
    "Seller_Type": "Dealer",
    "Transmission": "Manual",
    "Owner": 0
}

price = predict_car_price(car)

print("Predicted Car Price:", price, "Lakhs")
print("Predicted Car Price in Rupees:", price * 100000)
