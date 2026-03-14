import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

from app.db_tools import consultar_ventas_del_dia
from app.report_builder import generar_grafica, crear_pdf
from app.notifier import enviar_notificacion

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / os.getenv("OUTPUT_DIR", "outputs")
REPORT_NAME = os.getenv("REPORT_NAME", "reporte_ventas_diario.pdf")


def preparar_datos(df):
    if "fecha" in df.columns:
        df["fecha"] = df["fecha"].astype(str)

    if "hora" not in df.columns and "fecha" in df.columns:
        df["hora"] = df["fecha"].str[11:13]

    return df


def generar_resumen_llm(df):
    contenido = df.to_string(index=False) if not df.empty else "No hay ventas registradas hoy."

    prompt = f"""
Analiza la siguiente información de ventas del día y redacta un resumen breve y claro en español.

Datos:
{contenido}
""".strip()

    respuesta = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return respuesta.text


def main():
    print("Iniciando proceso de reporte...\n")

    OUTPUT_DIR.mkdir(exist_ok=True)

    df = consultar_ventas_del_dia()
    df = preparar_datos(df)

    resumen = generar_resumen_llm(df)
    print("Resumen generado por Gemini:\n")
    print(resumen)
    print()

    ruta_imagen = OUTPUT_DIR / "grafica_ventas.png"
    ruta_pdf = OUTPUT_DIR / REPORT_NAME

    if not df.empty:
        generar_grafica(df, str(ruta_imagen))

    crear_pdf(df, str(ruta_pdf), str(ruta_imagen))
    enviar_notificacion(str(ruta_pdf))

    print(f"Reporte guardado en: {ruta_pdf}")


if __name__ == "__main__":
    main()