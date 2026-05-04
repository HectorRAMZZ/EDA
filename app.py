import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Exploración de Datos", layout="wide")

st.title("Aplicativo de Exploración de Datos")

# Subida de archivo CSV
uploaded_file = st.file_uploader("Sube tu archivo CSV", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        
        st.success("Archivo cargado correctamente")
        
        st.subheader("Vista previa de los datos (df.head())")
        st.dataframe(df.head())

        # Selección de columnas numéricas
        numeric_columns = df.select_dtypes(include=['number']).columns.tolist()

        if len(numeric_columns) < 2:
            st.warning("Se necesitan al menos dos columnas numéricas para calcular correlación.")
        else:
            st.subheader("Selecciona columnas para el análisis de correlación")
            selected_columns = st.multiselect(
                "Columnas numéricas",
                numeric_columns,
                default=numeric_columns[:2]
            )

            if len(selected_columns) >= 2:
                st.subheader("Matriz de correlación")

                corr_matrix = df[selected_columns].corr()

                fig, ax = plt.subplots()
                sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', ax=ax)
                st.pyplot(fig)
            else:
                st.info("Selecciona al menos dos columnas para generar la correlación.")

    except Exception as e:
        st.error(f"Error al procesar el archivo: {e}")
else:
    st.info("Sube un archivo CSV para comenzar.")

# Instrucciones para ejecución
st.sidebar.title("Instrucciones")
st.sidebar.write("""
1. Sube un archivo CSV.
2. Visualiza los datos.
3. Selecciona columnas numéricas.
4. Observa la matriz de correlación.
""")
