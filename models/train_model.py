import os
import pandas as pd
import joblib

from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor
)

df = pd.read_csv(r"E:\nitin\dataset\clean_retail_sales.csv")

df = df.sample(n=300000, random_state=42)

print(df.shape)

df["date"] = pd.to_datetime(df["date"])

categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()

if "date" in categorical_cols:
    categorical_cols.remove("date")

# remove date
# categorical_cols = categorical_cols.drop("date")

df = pd.get_dummies(
    df,
    columns=categorical_cols,
    drop_first=True
)
print("\nColumns after encoding:")
print(df.columns.tolist())

df = df.sort_values("date")

train_size = int(len(df) * 0.8)

train_df = df.iloc[:train_size]
test_df = df.iloc[train_size:]

X_train = train_df.drop(columns=["sales", "date"])
y_train = train_df["sales"]

X_test = test_df.drop(columns=["sales", "date"])
y_test = test_df["sales"]

models = {

    "Linear Regression":
        LinearRegression(),

    "Decision Tree":
        DecisionTreeRegressor(random_state=42),

    "Random Forest":
        RandomForestRegressor(
        n_estimators=25,
        max_depth=12,
        min_samples_leaf=5,
        random_state=42,
        n_jobs=-1
    ),

    "Gradient Boosting":
        GradientBoostingRegressor(
            random_state=42
        )
}

results = []

best_model = None
best_score = -999

for name, model in models.items():
    print("Object columns:", X_train.select_dtypes(include=["object"]).columns.tolist())
    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    mae = mean_absolute_error(y_test, prediction)

    

    rmse = root_mean_squared_error(y_test, prediction)

    r2 = r2_score(y_test, prediction)

    results.append([name, mae, rmse, r2])

    print("MAE :", mae)
    print("RMSE:", rmse)
    print("R2 :", r2)

    if r2 > best_score:
        best_score = r2
        best_model = model


result_df = pd.DataFrame(
    results,
    columns=[
        "Model",
        "MAE",
        "RMSE",
        "R2 Score"
    ]
)

print(result_df)
os.makedirs("models", exist_ok=True)

joblib.dump(best_model, "models/forecast_model.pkl")
joblib.dump(X_train.columns.tolist(), "models/feature_columns.pkl")

print("Model and feature columns saved successfully.")

print("\nBest model saved successfully.")
