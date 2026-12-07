import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

df = pd.read_csv("dataset/cleaned_dataset.csv")
df.columns = df.columns.str.strip()

x = df.drop(["Selling_Price", "Car_Name"], axis=1)
y = df["Selling_Price"]

x = pd.get_dummies(x, drop_first=True)

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

model=RandomForestRegressor(n_estimators=100,random_state=42)

model.fit(x_train,y_train)

y_prediction=model.predict(x_test)

mae=mean_absolute_error(y_test,y_prediction)
mse=mean_squared_error(y_test,y_prediction)
r2=r2_score(y_test,y_prediction)

print("Model Training Completed!")
print("MAE:", mae)
print("MSE:", mse)
print("R2 Score:", r2)

joblib.dump(model, "models/car_price_model.pkl")
joblib.dump(x.columns.tolist(), "models/feature_columns.pkl")

print("\n Model Saved Successfully")