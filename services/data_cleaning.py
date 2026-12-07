import pandas as pd

def load_data():
    df=pd.read_csv("dataset/car_data.csv")
    return df
def check_missing_values(df):
    print("missing values")
    print(df.isnull().sum())

def remove_duplicate(df):
    print("remove duplicates")
    print(df.duplicated())
    return df
def convert_data_type(df):
    numeric_columns = [
        "Year", "Selling_Price", "Present_Price",
        "Kms_Driven", "Owner"
    ]
    for column in numeric_columns:
        df[column]=pd.to_numeric(df[column], errors="coerce")
    return df

def remove_invalid_data(df):
    df=df.dropna(subset=["Year", "Selling_Price", "Present_Price",
        "Kms_Driven", "Fuel_Type", "Seller_Type",
        "Transmission", "Owner"])
    df=df[df["Selling_Price"]>0]
    df=df[df["Present_Price"]>0]
    df=df[df["Kms_Driven"]>=0]
    return df

def clean_data():
    df=load_data()
    print("Original Dataset: ",df.shape)
    check_missing_values(df)
    df=remove_duplicate(df)
    df=remove_invalid_data(df)
    df=convert_data_type(df)
    print("\n Converted Dataset",df.shape)

    df.to_csv("dataset/cleaned_dataset.csv",index=False)
    print("Cleaned dataset saved successfully")
    return df

if __name__=="__main__":
    clean_data()