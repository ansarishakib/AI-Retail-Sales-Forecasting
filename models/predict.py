import joblib
import pandas as pd
from datetime import datetime

# Load model and feature names
model = joblib.load("models/forecast_model.pkl")
feature_columns = joblib.load("models/feature_columns.pkl")


def predict_sales(store_id, item_id, price, promo, date):

    date = pd.to_datetime(date)

    data = pd.DataFrame({
        "price": [price],
        "promo": [promo],
        "weekday": [date.weekday()],
        "month": [date.month],
        "year": [date.year],
        "day": [date.day],
        "week": [date.isocalendar().week],
        "quarter": [date.quarter],
        "dayofyear": [date.dayofyear],
        "is_weekend": [1 if date.weekday() >= 5 else 0],
        "store_id": [f"store_{store_id}"],
        "item_id": [f"item_{item_id}"]
    })

    # One-hot encode exactly like training
    data = pd.get_dummies(data)

    # Match training columns
    data = data.reindex(columns=feature_columns, fill_value=0)

    prediction = model.predict(data)

    return prediction[0]


if __name__ == "__main__":

    prediction = predict_sales(
        store_id=10,
        item_id=20,
        price=45.5,
        promo=1,
        date="2024-07-15"
    )

    print(f"Predicted Sales: {prediction:.2f}")