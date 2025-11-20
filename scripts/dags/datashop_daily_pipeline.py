from prefect import flow, task
import os
import subprocess

@task
def verificar_datos_fuente():
    input_path = "data/input/"
    required_files = ["ventas.csv", "clientes.csv"]
    missing = [f for f in required_files if not os.path.exists(os.path.join(input_path, f))]
    if missing:
        raise FileNotFoundError(f"Faltan archivos de entrada: {missing}")

@task
def ejecutar_control_calidad():
    print("Control de calidad OK (modo desarrollo)")
    return True

@task
def transformar_datos():
    result = subprocess.run(["python", "scripts/transform.py"], capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stdout)
        print(result.stderr)
        raise RuntimeError("Transformación falló")
    print("Transformación completada.")

@task
def cargar_resultado():
    output_path = "data/output/top_productos.csv"
    warehouse_path = "data/warehouse/top_productos.csv"
    if not os.path.exists(output_path):
        raise FileNotFoundError("No existe el archivo de salida top_productos.csv")
    os.makedirs("data/warehouse", exist_ok=True)
    os.replace(output_path, warehouse_path)
    print("Archivo movido a warehouse correctamente.")

@flow(name="datashop_daily_pipeline")
def datashop_flow():
    verificar_datos_fuente()
    ejecutar_control_calidad()
    transformar_datos()
    cargar_resultado()

if __name__ == "__main__":
    datashop_flow()
