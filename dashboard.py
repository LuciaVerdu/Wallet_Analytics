import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# 1. Configuración de la página
st.set_page_config(page_title="Wallet Analytics", layout="wide")

st.title("💰 Wallet Analytics: Dashboard Financiero")
st.markdown("Bienvenidx a tu panel de control. Aquí analizamos los datos en tiempo real.")

# 2. Conexión a la Base de Datos
db_connection_str = 'sqlite:///./wallet.db'
db_connection = create_engine(db_connection_str)

# 3. Cargar datos con Pandas
try:
    with db_connection.connect() as conn:
        df = pd.read_sql("SELECT * FROM transactions", conn)
        df_users = pd.read_sql("SELECT * FROM users", conn)
except Exception as e:
    st.error(f"Error al conectar con la base de datos: {e}")
    st.stop()

# 4. Métricas
col1, col2, col3 = st.columns(3)
col1.metric("Total Usuarios", len(df_users))
col2.metric("Transacciones", len(df))
# Formato de dinero con comas y 2 decimales
col3.metric("Dinero Movido", f"${df['amount'].sum():,.2f}")

# 5. Gráfico
st.subheader(" Gastos por Categoría")
gastos = df.groupby("category")["amount"].sum()
st.bar_chart(gastos)

# 6. Tabla de datos
st.subheader("📋 Detalle de Transacciones recientes")
st.dataframe(df.tail(10)) # Mostramos las últimas 10