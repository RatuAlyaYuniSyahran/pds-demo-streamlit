import folium
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

st.set_page_config(page_title="Dashboard SKP & Peta", layout="wide")
st.title("Pemrograman Data Science - Streamlit")

tab1, tab2, tab3 = st.tabs([
    "Praktikum 2: Cek Judul & Status SKP",
    "Praktikum 3: Peta Folium",
    "Praktikum 4: Pie Chart Keilmuan",
])

with tab1:
    st.subheader("Cek Judul dan Status SKP")
    df = pd.read_excel("data_skp.xlsx")
    df["status"] = "Lulus"
    df["status_judul"] = df["JUDUL"].apply(
        lambda x: "Judul Kosong" if pd.isnull(x) or x == "" else "Ada Judul"
    )
    st.subheader("Data SKP")
    st.dataframe(df)

with tab2:
    st.subheader("Contoh Integrasi Folium + Streamlit")
    center_lat = -2.5489
    center_lon = 118.0149
    m = folium.Map(location=[center_lat, center_lon], zoom_start=5)
    st_folium(m, width=700, height=500)

with tab3:
    st.subheader("Pie Chart Keilmuan SKP")
    df = pd.read_excel("data_skp.xlsx")
    grouped = df.groupby("keilmuan")["JUDUL"].count().reset_index()

    labels = grouped["keilmuan"]
    values = grouped["JUDUL"]

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title("Proporsi Judul Penelitian Berdasarkan Keilmuan")

    st.pyplot(fig)

    st.subheader("Tabel Data Per Keilmuan")
    st.dataframe(grouped)