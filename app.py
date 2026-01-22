import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import streamlit.components.v1 as components

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Prediksi Rumah Subsidi", layout="wide")

# --- FUNGSI AUTO SCROLL KE ATAS ---
def scroll_ke_atas():
    js = "<script>window.parent.document.querySelector('section.main').scrollTo(0, 0);</script>"
    components.html(js, height=0)

# --- INISIALISASI MEMORI (SESSION STATE) ---
if 'riwayat_input' not in st.session_state:
    st.session_state.riwayat_input = []

# --- DATA HISTORIS (Jurnal 2020-2024) ---
data_riil = {
    'Tahun': [2020, 2021, 2022, 2023, 2024],
    'X1': [1, 2, 3, 4, 5],
    'X2': [3.75, 3.50, 5.50, 6.00, 6.25],
    'Y': [855, 1240, 1680, 1450, 1111],
    'Kategori': 'DATA RIIL (Jurnal)'
}
df_asal = pd.DataFrame(data_riil)

# --- LOGIKA REGRESI ---
a, b1, b2 = 462.52, -88.19, 213.85

# --- SIDEBAR INPUT ---
st.sidebar.header("🔍 Input Parameter")
input_tahun = st.sidebar.number_input("Tahun Prediksi", min_value=2000, max_value=2040, value=2025)
input_bunga = st.sidebar.number_input("Suku Bunga BI (%)", min_value=0.0, max_value=15.0, value=6.25, format="%.2f")

# Hitung Prediksi Saat Ini
periode_skrg = input_tahun - 2019
hasil_skrg = int(a + (b1 * periode_skrg) + (b2 * input_bunga))

# Tombol Tambah ke Tabel
if st.sidebar.button("Tambah ke Tabel Statistik"):
    st.session_state.riwayat_input.append({
        'Tahun': input_tahun,
        'X1': periode_skrg,
        'X2': input_bunga,
        'Y': hasil_skrg,
        'Kategori': 'DATA PREDIKSI'
    })
    scroll_ke_atas()
    st.sidebar.success(f"Data {input_tahun} Disimpan!")

if st.sidebar.button("Reset Riwayat"):
    st.session_state.riwayat_input = []
    st.rerun()

# --- PENGOLAHAN DATA GABUNGAN ---
df_input = pd.DataFrame(st.session_state.riwayat_input)
df_final = pd.concat([df_asal, df_input]).sort_values(by='Tahun').reset_index(drop=True)

# Fungsi Indikator Selisih & Alasan Analisis Spesifik
def analisis_mendalam(row_idx, df):
    if row_idx == 0:
        return "-", "Titik awal perhitungan data."
    
    curr = df.iloc[row_idx]
    prev = df.iloc[row_idx-1]
    diff = int(curr['Y'] - prev['Y'])
    
    # Logika Alasan berdasarkan koefisien Regresi
    # b1 (-88.19) = Tren penurunan seiring waktu
    # b2 (+213.85) = Kenaikan bunga justru memicu pembelian (Panic Buying)
    
    if diff > 0:
        indikator = f"🟢 ↑ +{diff} Unit"
        if curr['X2'] > prev['X2']:
            alasan = "Naik karena fenomena 'Panic Buying' akibat kenaikan suku bunga."
        else:
            alasan = "Naik karena faktor permintaan pasar yang sedang tinggi."
    elif diff < 0:
        indikator = f"🔴 ↓ -{abs(diff)} Unit"
        if curr['X1'] > prev['X1']:
            alasan = "Turun akibat tren penurunan tahunan (pengaruh koefisien periode waktu)."
        else:
            alasan = "Turun karena koreksi pasar pada periode tersebut."
    else:
        indikator = "⚪ Tetap"
        alasan = "Volume penjualan stabil dibanding tahun sebelumnya."
    
    return indikator, alasan

# Menambahkan analisis ke tabel
res_analisis = [analisis_mendalam(i, df_final) for i in range(len(df_final))]
df_final['Analisis Selisih'] = [x[0] for x in res_analisis]
df_final['Alasan Penjualan'] = [x[1] for x in res_analisis]

# --- TAMPILAN UTAMA ---
st.markdown("<div id='top'></div>", unsafe_allow_html=True)
st.markdown("<h1 style='text-align: center;'>🏘️ Dashboard Analisis Prediksi Penjualan</h1>", unsafe_allow_html=True)
st.write("---")

# 1. HASIL PEREDIKSI (Metric Utama)
st.subheader("📊 Hasil Prediksi")
col_m1, col_m2, col_m3 = st.columns([1, 2, 1])
with col_m2:
    ref_val = 855 if input_tahun < 2020 else 1111
    diff_metric = hasil_skrg - ref_val
    st.metric(label=f"Prediksi Unit Terjual ({input_tahun})", value=f"{hasil_skrg} Unit", delta=f"{diff_metric} Unit vs Referensi")
    st.caption(f"Parameter: Suku Bunga {input_bunga}% | Koefisien Bunga: +213.85 (Panic Buying)")

st.write("---")

# 2. TABEL DAN GRAFIK
col_tab, col_gra = st.columns([2, 1.8])

with col_tab:
    st.subheader("📋 Tabel Statistik & Alasan")
    df_tampil = df_final.copy()
    df_tampil['Tahun'] = df_tampil['Tahun'].astype(str)
    # Tampilkan tabel dengan kolom alasan
    st.table(df_tampil[['Tahun', 'Y', 'Analisis Selisih', 'Alasan Penjualan']].rename(columns={'Y': 'Total Unit'}))

with col_gra:
    st.subheader("📈 Visualisasi Tren")
    fig = go.Figure()
    # Data Aktual
    fig.add_trace(go.Scatter(x=df_asal['Tahun'], y=df_asal['Y'], name='Data Aktual', line=dict(color='#1E3A8A', width=4), mode='lines+markers'))
    # Garis Proyeksi
    ref_thn_p = 2020 if input_tahun < 2020 else 2024
    ref_val_p = 855 if input_tahun < 2020 else 1111
    fig.add_trace(go.Scatter(x=[ref_thn_p, input_tahun], y=[ref_val_p, hasil_skrg], name='Arah Tren',
                             line=dict(color="green" if hasil_skrg > ref_val_p else "red", dash='dot', width=3),
                             marker=dict(size=12, symbol='star')))
    
    fig.update_layout(xaxis=dict(tickformat="d"), template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

st.info("**Penjelasan Singkat:** Penurunan terjadi karena tren periode ($X_1$) negatif, sedangkan kenaikan dipicu oleh suku bunga ($X_2$) yang memicu konsumen membeli lebih cepat.")