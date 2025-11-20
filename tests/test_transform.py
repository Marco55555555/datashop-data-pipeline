import pandas as pd
from scripts.transform import compute_metrics

def test_calculate_total_sales():
    data = {
        "product": ["A", "B"],
        "quantity": [2, 3],
        "price": [10, 20]
    }
    df = pd.DataFrame(data)
    metrics, _ = compute_metrics(df)
    assert metrics["ventas_totales"] == 2*10 + 3*20

def test_find_top_product():
    data = {
        "product": ["A", "A", "B"],
        "quantity": [1, 1, 10],
        "price": [5, 5, 1]
    }
    df = pd.DataFrame(data)
    metrics, top = compute_metrics(df)
    assert metrics["top_1_producto"] == "B"

def test_handle_empty_data():
    df = pd.DataFrame(columns=["product", "quantity", "price"])
    with pd.option_context("mode.use_inf_as_na", True):
        metrics, top = compute_metrics(df.assign(quantity=pd.to_numeric(df.get("quantity", None))))
    assert metrics["ventas_totales"] == 0
    assert metrics["cantidad_total_vendida"] == 0
    assert top.empty
