🏠 Website Prediksi Penjualan Rumah Subsidi di Kota Serang

Menggunakan Metode Regresi Linear Berganda

📌 Deskripsi Proyek

Repository ini berisi pengembangan aplikasi website prediksi penjualan perumahan subsidi di Kota Serang yang dibangun berdasarkan jurnal penelitian berjudul:

“Prediksi Jumlah Penjualan Perumahan Subsidi di Kota Serang Menggunakan Regresi Linear”

Aplikasi ini bertujuan untuk membantu pengembang perumahan dan pihak terkait dalam memprediksi jumlah unit rumah subsidi yang akan terjual berdasarkan data historis dan indikator ekonomi, khususnya periode waktu dan suku bunga Bank Indonesia (BI Rate).

🎯 Tujuan Penelitian & Aplikasi

Memprediksi jumlah penjualan rumah subsidi di Kota Serang

Menganalisis pengaruh tren waktu (X₁) dan suku bunga BI (X₂) terhadap penjualan

Menyajikan hasil prediksi dalam bentuk dashboard interaktif berbasis web

Mengimplementasikan metode Regresi Linear Berganda ke dalam sistem nyata

🧠 Metodologi

Metode yang digunakan dalam penelitian dan aplikasi ini adalah Regresi Linear Berganda, dengan persamaan umum:

<img width="207" height="54" alt="image" src="https://github.com/user-attachments/assets/7699750d-dee1-4964-a0ce-8b0d765fa810" />
​

Variabel Penelitian

Y (Variabel Dependen) : Jumlah penjualan rumah subsidi (unit)

X₁ (Variabel Independen) : Periode waktu (tahun)

X₂ (Variabel Independen) : Suku bunga BI (%)

Data yang digunakan merupakan data sekunder periode 2020–2024 yang bersumber dari:

BP Tapera (penjualan rumah subsidi)

Bank Indonesia (BI 7-Day Reverse Repo Rate)

📊 Hasil & Temuan

Model regresi mampu menggambarkan pola penjualan rumah subsidi berdasarkan data historis

Variabel waktu menunjukkan adanya tren perubahan penjualan dari tahun ke tahun

Suku bunga BI berpengaruh terhadap keputusan pembelian, dengan indikasi perilaku percepatan pembelian (panic buying) pada kondisi tertentu

Model bersifat sederhana, mudah diinterpretasikan, dan cocok untuk perencanaan awal

⚙️ Fitur Aplikasi

✅ Input tahun prediksi
✅ Input suku bunga BI
✅ Prediksi jumlah unit terjual
✅ Tabel statistik & analisis selisih tahunan
✅ Visualisasi tren penjualan
✅ Dashboard hasil prediksi
✅ Reset riwayat data

<img width="1349" height="539" alt="bb" src="https://github.com/user-attachments/assets/28239512-7b12-44bf-9fc0-ba6a6c91dbbe" />

<img width="1366" height="728" alt="b" src="https://github.com/user-attachments/assets/bc5711ae-0ee1-4321-8d98-0c956fc3ed2e" />

🖥️ Teknologi yang Digunakan

1. Python
2. Streamlit
3. Pandas
4. NumPy
5. Matplotlib / Plotly
6. Scikit-learn


🚀 Cara Menjalankan Aplikasi
# Clone repository
git clone https://github.com/username/Website-Prediksi-Penjualan-Rumah-Subsidi-Di-Kota-Serang.git

# Masuk ke folder project
cd Website-Prediksi-Penjualan-Rumah-Subsidi-Di-Kota-Serang

# Install dependency
pip install -r requirements.txt

# Jalankan aplikasi
streamlit run app.py

