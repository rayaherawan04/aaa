import pandas as pd
import streamlit as st

st.title("Dashboard Penjualan harian kantin")

# Baca langsung file CSV tanpa file_uploader
df = pd.read_csv("data_penjualan_kantin.csv")

prodi = st.sidebar.selectbox("kategori", df["kategori"].unique())
data = df[df["kategori"] == prodi]

kol1, kol2 = st.columns(2)
kol1.metric("Jumlah jajanan", len(data))
rata = round(data["jumlah laku"].mean(), 1)
kol2.metric("Rata-rata laku", rata)

tab1, tab2 = st.tabs(["Tabel", "Grafik"])
tab1.dataframe(data)
tab2.bar_chart(data, x="nama jajan", y="jumlah laku")