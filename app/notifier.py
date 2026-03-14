import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


def enviar_notificacion(ruta_pdf):
    remitente = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASSWORD")
    destino = os.getenv("EMAIL_DESTINO")

    mensaje = EmailMessage()
    mensaje["Subject"] = "Reporte diario de ventas generado"
    mensaje["From"] = remitente
    mensaje["To"] = destino
    mensaje.set_content("El reporte diario de ventas fue generado correctamente y se adjunta en este mensaje.")

    with open(ruta_pdf, "rb") as archivo:
        datos = archivo.read()
        mensaje.add_attachment(
            datos,
            maintype="application",
            subtype="pdf",
            filename=os.path.basename(ruta_pdf)
        )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
        servidor.login(remitente, password)
        servidor.send_message(mensaje)
