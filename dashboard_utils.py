import pandas as pd
import json

print("dashboard.py is executing")
class Dashboard:

    def __init__(self):

        self.df = pd.read_csv("dataset/dashboard_data.csv")
        self.df["date"] = pd.to_datetime(self.df["date"])

    # -----------------------------
    
    # KPI Cards
    # -----------------------------

    def get_kpis(self):

        return {

            "total_records": len(self.df),

            "total_stores": self.df["store_id"].nunique(),

            "total_products": self.df["item_id"].nunique(),

            "best_model": "Random Forest"

        }
    # -----------------------------
    # Model Performance
    # -----------------------------

    def model_performance(self):

        return {

            "model": "Random Forest",

            "r2": 0.912,

            "mae": 3.71,

            "rmse": 4.84

        }
    # -----------------------------
    # AI Business Insights
    # -----------------------------

    def business_insights(self):

        # Best Store
        best_store = (
            self.df.groupby("store_id")["sales"]
            .sum()
            .idxmax()
        )

        # Best Product
        best_product = (
            self.df.groupby("item_id")["sales"]
            .sum()
            .idxmax()
        )

        # Average Sales
        avg_sales = round(self.df["sales"].mean(), 2)

        # Promotion Impact
        promo_sales = (
            self.df.groupby("promo")["sales"]
            .mean()
        )

        impact = round(
            ((promo_sales[1] - promo_sales[0]) / promo_sales[0]) * 100,
            2
        )

        return {

            "best_store": best_store,

            "best_product": best_product,

            "average_sales": avg_sales,

            "promotion_impact": impact,

            "best_model": "Random Forest",

            "accuracy": "91.2%"

        }
    # -----------------------------
    # Monthly Sales
    # -----------------------------

    def monthly_sales(self):

        monthly = (
            self.df.groupby("month")["sales"]
            .sum()
            .reset_index()
        )

        return {

            "labels": monthly["month"].tolist(),

            "values": monthly["sales"].tolist()

        }

    # -----------------------------
    # Promotion Analysis
    # -----------------------------

    def promotion_analysis(self):

        promo = (
            self.df.groupby("promo")["sales"]
            .sum()
            .reset_index()
        )

        return {

            "labels": ["No Promotion", "Promotion"],

            "values": promo["sales"].tolist()

        }
    # -----------------------------
    # Top 10 Stores
    # -----------------------------

    def top_stores(self):

        stores = (
            self.df.groupby("store_id")["sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        return {
            "labels": stores.index.tolist(),
            "values": stores.values.tolist()
        }


    # -----------------------------
    # Top 10 Products
    # -----------------------------

    def top_products(self):

        products = (
            self.df.groupby("item_id")["sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        return {
            "labels": products.index.tolist(),
            "values": products.values.tolist()
        }
    # -----------------------------
    # Sales Distribution
    # -----------------------------

    def sales_distribution(self):

        bins = [0, 20, 40, 60, 80, 100, 120]

        categories = [
            "0-20",
            "20-40",
            "40-60",
            "60-80",
            "80-100",
            "100-120"
        ]

        counts = (
            pd.cut(self.df["sales"], bins=bins, labels=categories)
            .value_counts()
            .sort_index()
        )

        return {

            "labels": categories,

            "values": counts.tolist()

        }
    # -----------------------------
    # Price vs Sales
    # -----------------------------

    def price_vs_sales(self):

        sample = self.df.sample(1000, random_state=42)

        return {

            "price": sample["price"].round(2).tolist(),

            "sales": sample["sales"].round(2).tolist()

        }