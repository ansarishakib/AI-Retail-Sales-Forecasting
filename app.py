from flask import Flask, render_template, request
from models.predict import predict_sales
import pandas as pd
import json
from dashboard_utils import Dashboard



app = Flask(__name__)
dashboard = Dashboard()

# df = pd.read_csv("dataset/clean_retail_sales.csv")
# df["date"] = pd.to_datetime(df["date"])


@app.route("/")
def home():

    kpi = dashboard.get_kpis()

    monthly = dashboard.monthly_sales()
    promo = dashboard.promotion_analysis()

    top_store = dashboard.top_stores()
    top_product = dashboard.top_products()

    sales_dist = dashboard.sales_distribution()
    price_sales = dashboard.price_vs_sales()

    performance = dashboard.model_performance()
    insights = dashboard.business_insights()

    return render_template(

        "index.html",

        prediction=None,

        kpi=kpi,
        performance=performance,
        insights=insights,

        monthly_labels=json.dumps(monthly["labels"]),
        monthly_values=json.dumps(monthly["values"]),

        promo_labels=json.dumps(promo["labels"]),
        promo_values=json.dumps(promo["values"]),

        top_store_labels=json.dumps(top_store["labels"]),
        top_store_values=json.dumps(top_store["values"]),

        top_product_labels=json.dumps(top_product["labels"]),
        top_product_values=json.dumps(top_product["values"]),

        sales_dist_labels=json.dumps(sales_dist["labels"]),
        sales_dist_values=json.dumps(sales_dist["values"]),

        price_data=json.dumps(price_sales["price"]),
        sales_data=json.dumps(price_sales["sales"])

    )


@app.route('/predict', methods=['POST'])
def predict():

    store_id = int(request.form["store_id"])
    item_id = int(request.form["item_id"])
    price = float(request.form["price"])
    promo = int(request.form["promo"])

    date = request.form["date"]

    prediction = predict_sales(
        store_id,
        item_id,
        price,
        promo,
        date
    )

    kpi = dashboard.get_kpis()

    monthly = dashboard.monthly_sales()
    promo = dashboard.promotion_analysis()

    top_store = dashboard.top_stores()
    top_product = dashboard.top_products()

    sales_dist = dashboard.sales_distribution()
    price_sales = dashboard.price_vs_sales()
    performance = dashboard.model_performance()
    insights = dashboard.business_insights()

    return render_template(

        "index.html",

        prediction=round(prediction, 2),

        kpi=kpi,
        performance=performance,
        insights=insights,

        monthly_labels=json.dumps(monthly["labels"]),
        monthly_values=json.dumps(monthly["values"]),

        promo_labels=json.dumps(promo["labels"]),
        promo_values=json.dumps(promo["values"]),

        top_store_labels=json.dumps(top_store["labels"]),
        top_store_values=json.dumps(top_store["values"]),

        top_product_labels=json.dumps(top_product["labels"]),
        top_product_values=json.dumps(top_product["values"]),

        sales_dist_labels=json.dumps(sales_dist["labels"]),
        sales_dist_values=json.dumps(sales_dist["values"]),

        price_data=json.dumps(price_sales["price"]),
        sales_data=json.dumps(price_sales["sales"])

    )


if __name__ == "__main__":
    app.run(debug=True)