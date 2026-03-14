import os
import psycopg2
import pandas as pd
from dotenv import load_dotenv

load_dotenv()


def obtener_conexion():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )


def consultar_ventas_del_dia():
    query = """
        SELECT
            venta_id,
            fecha,
            producto_id,
            producto_sku,
            producto_nombre,
            cantidad,
            precio_unitario,
            total,
            created_at
        FROM ventas
        WHERE DATE(fecha) = CURRENT_DATE
        ORDER BY fecha ASC;
    """

    with obtener_conexion() as conn:
        df = pd.read_sql(query, conn)

    return df