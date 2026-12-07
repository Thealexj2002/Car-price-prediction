import pandas as pd
import joblib

model=joblib.load("models/car_price_model.pkl")
feature_columns=joblib.load("models/feature_columns.pkl")
def predict_car_price(car_detail):
    input_data=pd.DataFrame([car_detail])
    input_data=pd.get_dummies(input_data,drop_first=True)
    input_data=input_data.reindex(columns=feature_columns,fill_value=0)
    
    prediction=model.predict(input_data)
    return round(float(prediction[0]),2)


