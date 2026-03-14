import os
from datetime import datetime
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def generar_grafica(df, ruta_imagen):
    ventas_por_hora = df.groupby("hora")["total"].sum()

    plt.figure(figsize=(8, 4))
    plt.plot(ventas_por_hora.index, ventas_por_hora.values, marker="o")
    plt.title("Ventas por hora")
    plt.xlabel("Hora")
    plt.ylabel("Total vendido")
    plt.tight_layout()
    plt.savefig(ruta_imagen)
    plt.close()


def crear_pdf(df, ruta_pdf, ruta_imagen):
    pdf = canvas.Canvas(ruta_pdf, pagesize=letter)
    pdf.setTitle("Reporte Diario de Ventas")

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 750, "Reporte Diario de Ventas")

    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, 730, f"Fecha de generación: {datetime.now().strftime('%Y-%m-%d %H:%M')}")

    total_registros = len(df)
    total_vendido = df["total"].sum() if not df.empty else 0
    promedio_venta = df["total"].mean() if not df.empty else 0

    pdf.drawString(50, 700, f"Cantidad de ventas: {total_registros}")
    pdf.drawString(50, 680, f"Total vendido: Q{total_vendido:.2f}")
    pdf.drawString(50, 660, f"Promedio por venta: Q{promedio_venta:.2f}")

    if os.path.exists(ruta_imagen):
        pdf.drawImage(ruta_imagen, 50, 380, width=500, height=220)

    pdf.save()