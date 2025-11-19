import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

st.write("Hola desde Streamlit")

# streamlit run app.py

st.title("EDA Titanic 🛳️")
df = pd.read_csv('https://raw.githubusercontent.com/datasciencedojo/datasets/refs/heads/master/titanic.csv')

st.header("Carga de datos del dataset")
st.dataframe(df)

st.subheader("Informacion Basica")
col1, col2, col3 = st.columns(3)
col1.metric("Filas", df.shape[0])
col2.metric("Columnas", df.shape[1])
col3.metric("Nulos Totales", df.isnull().sum().sum())

st.subheader("Valores Nulos")
st.write(df.isnull().sum())

st.subheader("Estadisticas")
st.write(df.describe())

st.subheader("Visualizaciones")

with st.expander("Distribucion de las Edades"):
    fig, ax = plt.subplots()
    sns.histplot(df['Age'].dropna() , kde=True, ax=ax)
    st.pyplot(fig)