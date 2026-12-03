import altair as alt
import pandas as pd
import streamlit as st

st.title("Dashboard Penjualan Harian Kantin")

# Upload file CSV
file = st.sidebar.file_uploader("Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)

    st.success("Data berhasil terhubung!")

    # Filter kategori
    kategori = st.sidebar.selectbox("Kategori", df["kategori"].unique())
    data = df[df["kategori"] == kategori]

    # Menampilkan metrik
    kol1, kol2, kol3 = st.columns(3)
    kol1.metric("Jumlah jajanan", len(data))
    kol2.metric("Rata-rata laku", round(data["jumlah laku"].mean(), 1))
    kol3.metric("Total laku", int(data["jumlah laku"].sum()))

    # Tabel dan grafik
    tab1, tab2 = st.tabs(["Tabel", "Grafik"])

    with tab1:
        st.dataframe(data)

    with tab2:
        chart = (
            alt.Chart(data)
            .mark_bar()
            .encode(
                x=alt.X("nama jajan:N", sort=None, title=None),
                y=alt.Y("jumlah laku:Q", scale=alt.Scale(domain=[0, None])),
                tooltip=["nama jajan", "jumlah laku"],
            )
        )
        st.altair_chart(chart, use_container_width=True)

else:
    st.info("Unggah CSV dengan kolom: nama jajan, kategori, jumlah laku")
