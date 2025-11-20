import pandas as pd

class DataQualityException(Exception):
    pass

def run_quality_checks(orders_csv, customers_csv):
    orders = pd.read_csv(orders_csv)
    customers = pd.read_csv(customers_csv)

    expected_orders_cols = {"order_id", "customer_id", "product_id", "quantity", "unit_price", "order_date"}
    expected_customers_cols = {"customer_id", "customer_name"}

    if not expected_orders_cols.issubset(orders.columns):
        raise DataQualityException("Faltan columnas en orders.csv")

    if not expected_customers_cols.issubset(customers.columns):
        raise DataQualityException("Faltan columnas en customers.csv")

    if orders["order_id"].isna().any():
        raise DataQualityException("order_id tiene valores nulos")

    if orders["customer_id"].isna().any():
        raise DataQualityException("customer_id tiene valores nulos")

    if (orders["quantity"] <= 0).any():
        raise DataQualityException("quantity contiene valores no positivos")

    if (orders["unit_price"] <= 0).any():
        raise DataQualityException("unit_price contiene valores no positivos")

    return True
