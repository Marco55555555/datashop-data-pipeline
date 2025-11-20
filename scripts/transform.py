import pandas as pd
import os
import json

def load_input_data(input_folder="data/input"):
    dataframes = []
    for file in os.listdir(input_folder):
        if file.endswith(".csv"):
            df = pd.read_csv(os.path.join(input_folder, file))
            dataframes.append(df)
    if not dataframes:
        raise ValueError("No se encontraron archivos CSV en data/input/")
    return pd.concat(dataframes, ignore_index=True)

def compute_metrics(df):
    df["total_sale"] = df["quantity"] * df["price"]

    ventas_totales = df["total_sale"].sum()
    cantidad_total = df["quantity"].sum()

    top_productos = (
        df.groupby("product")["total_sale"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .reset_index()
    )

    metrics = {
        "ventas_totales": float(ventas_totales),
        "cantidad_total_vendida": int(cantidad_total),
        "top_1_producto": top_productos.iloc[0]["product"],
    }

    return metrics, top_productos

def save_outputs(metrics, top_productos, output_folder="data/output"):
    os.makedirs(output_folder, exist_ok=True)

    json_path = os.path.join(output_folder, "resumen_metricas.json")
    with open(json_path, "w") as f:
        json.dump(metrics, f, indent=4)

    csv_path = os.path.join(output_folder, "top_productos.csv")
    top_productos.to_csv(csv_path, index=False)

def main():
    df = load_input_data()
    metrics, top_productos = compute_metrics(df)
    save_outputs(metrics, top_productos)
    print("Transformación completada.")

if __name__ == "__main__":
    main()
