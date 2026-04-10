import streamlit as st
import pandas as pd
import requests
from datetime import datetime

# --- PEGA AQUÍ TUS DATOS ---
API_KEY = "08e0a3176247b2d44a5c084315d37ffa0b36ee59e1acc963cb7fc0065d60c63495ee8ad7177d4b12"

st.set_page_config(page_title="Sistema de Cobros Pro", page_icon="💰")

st.title("🚀 Asistente de Cobros INDUCAN")
st.markdown("Sube tu Excel y enviaré los mensajes de **HOY** automáticamente.")

archivo = st.file_uploader("Sube tu archivo Excel", type=["xlsx"])

if archivo:
    df = pd.read_excel(archivo)
    st.write("### Datos cargados:")
    st.dataframe(df.head())

    if st.button("🚀 Iniciar Envío"):
        fecha_hoy = datetime.now().date()
        enviados = 0
        
        for index, fila in df.iterrows():
            fecha_cobro = pd.to_datetime(fila['Fecha']).date()
            
            if fecha_cobro == fecha_hoy:
                nombre = fila['Nombre']
                # Limpiamos el número para que sea puro texto
                numero = str(int(fila['Telefono'])) 
                mensaje = f"Hola {nombre}! 👋 Te recordamos tu cobro de {fila['Monto']} para hoy {fila['Fecha']}. {fila['Mensaje']}"
                
                # ENVÍO POR WASSENGER
                url = "https://api.wassenger.com/v1/messages"
                payload = {"phone": numero, "message": mensaje}
                headers = {"Content-Type": "application/json", "Token": API_KEY}
                
                response = requests.post(url, json=payload, headers=headers)
                
                if response.status_code == 201:
                    st.success(f"✅ Mensaje en cola para: {nombre}")
                    enviados += 1
                else:
                    st.error(f"❌ Error con {nombre}: {response.text}")
            
        st.balloons()
        st.info(f"Proceso completado. Enviados hoy: {enviados}")
