# TODO List - EDA Sample Superstore

## ⏺️ Tahapan yang Harus Dilalui

### Tahap 1: Persiapan Lingkungan
- [ ] Install Python 3.8+
- [ ] Install dependencies dengan `pip install -r requirements.txt`
- [ ] Pastikan dataset `data/SampleSuperstore.csv` tersedia

### Tahap 2: Load dan Eksplorasi Data
- [ ] Load dataset menggunakan Pandas
- [ ] Tampilkan shape dataset
- [ ] Tampilkan 5 baris pertama (head)
- [ ] Cek informasi tipe data (dtypes)
- [ ] Cek missing values

### Tahap 3: Data Cleaning
- [ ] Periksa dan tangani missing values (jika ada)
- [ ] Periksa duplikasi data
- [ ] Validasi tipe data

### Tahap 4: Analisis Statistik Deskriptif
- [ ] Hitung statistik deskriptif (mean, median, std, min, max)
- [ ] Analisis distribusi setiap variabel numerik
- [ ] Identifikasi outliers

### Tahap 5: Analisis Korelasi
- [ ] Hitung korelasi antar variabel numerik
- [ ] Buat heatmap korelasi
- [ ] Interpretasi hubungan antar variabel

### Tahap 6: Analisis Kategorikal
- [ ] Analisis Sales by Category
- [ ] Analisis Profit by Category
- [ ] Analisis Sales by Region
- [ ] Analisis Profit by Region
- [ ] Analisis Sales by Segment
- [ ] Analisis Profit by Segment

### Tahap 7: Analisis Lanjutan
- [ ] Analisis Sub-Category (Sales & Profit)
- [ ] Top 10 Kota dengan Sales tertinggi
- [ ] Top 10 State dengan Profit tertinggi
- [ ] Analisis Discount vs Profit

### Tahap 8: Interpretasi dan Insights
- [ ] Identifikasi pola/ tren dari visualisasi
- [ ] Catat insights temuan
- [ ] Buat rekomendasi berdasarkan temuan

---

## 📋 Tahapan Lanjutan (deep_analisis_cleaning.ipynb)

### Tahap 9: Data Cleaning Lanjutan
- [ ] Pemeriksaan missing values dengan heatmap
- [ ] Pemeriksaan dan hapus duplikasi data
- [ ] Validasi dan konversi tipe data
- [ ] Deteksi outliers menggunakan metode IQR
- [ ] Visualisasi distribusi sebelum cleaning

### Tahap 10: Analisis Univariat Lanjutan
- [ ] Statistik deskriptif lengkap (mean, median, variance, skewness, kurtosis)
- [ ] Histogram + KDE untuk setiap variabel numerik
- [ ] Analisis variabel kategorikal (value counts)
- [ ] Visualisasi distribusi dengan histogram

### Tahap 11: Analisis Multivariat
- [ ] Correlation matrix dengan heatmap
- [ ] Pairplot hubungan antar variabel numerik
- [ ] Scatter plot dengan hue (Segment/Category)
- [ ] Grouped boxplot (kategorik vs numerik)
- [ ] Pivot table multi-kategori

### Tahap 12: Analisis Relasi Antar Variabel
- [ ] Korelasi Pearson dengan uji signifikansi
- [ ] Korelasi Spearman
- [ ] Regression plot (Discount vs Sales/Profit)
- [ ] Regression plot (Quantity vs Sales/Profit)
- [ ] ANOVA - Pengaruh kategori terhadap profit
- [ ] Violin plot distribusi

### Tahap 13: Ringkasan & Insights
- [ ] Dokumentasi temuan utama
- [ ] Interpretasi hasil statistik

### Tahap 14: Flask Dashboard
- [ ] Install Flask (`pip install flask`)
- [ ] Buat file `app.py` dengan konfigurasi Flask
- [ ] Buat folder `templates/` dan `static/images/`
- [ ] Buat template HTML dashboard
- [ ] Jalankan Flask app (`python app.py`)
- [ ] Buka browser ke `http://127.0.0.1:5000`
- [ ] Verifikasi semua visualisasi tampil dengan benar

### Tahap 15: Combobox Filter pada Dashboard
- [ ] Tambahkan dropdown Region di Profit Analytics
- [ ] Tambahkan dropdown Category di Profit Analytics
- [ ] Buat API endpoint `/api/profit` untuk merespons filter
- [ ] Implementasi AJAX/JavaScript untuk update profit real-time
- [ ] Verifikasi filter berfungsi dengan benar

### Tahap 16: Profit Prediction Model
- [ ] Load dan prepare dataset
- [ ] Encoding variabel kategorikal
- [ ] Split data train/test (80/20)
- [ ] Training 6 model (Linear, Ridge, Lasso, Decision Tree, Random Forest, Gradient Boosting)
- [ ] Evaluasi model dengan RMSE, MAE, R² Score
- [ ] Bandingkan performa model
- [ ] Pilih best model (Random Forest)
- [ ] Analisis Feature Importance
- [ ] Visualisasi Actual vs Predicted
- [ ] Cross Validation (5-fold)
- [ ] Simpan model (.pkl)

### Tahap 17: Prediction Dashboard
- [ ] Install scikit-learn & joblib
- [ ] Tambahkan route `/prediction` di app.py
- [ ] Buat template `templates/prediction.html`
- [ ] Tambahkan combobox Model, Category, Region
- [ ] Buat API endpoint `/api/predict`
- [ ] Implementasi JavaScript untuk prediksi real-time
- [ ] Tambahkan chart profit by region/category
- [ ] Verifikasi prediction dashboard berfungsi

---

## 🏁 Tahapan Selesai

Setelah semua checklist di atas selesai, jalankan ulang kedua notebook untuk memastikan semua cell berjalan dengan benar tanpa error.

## ✅ Checklist Final

- [ ] Semua cell di ANALISIS EDA.ipynb berhasil dijalankan
- [ ] Semua cell di deep_analisis_cleaning.ipynb berhasil dijalankan
- [ ] Semua cell di profit_prediction_model.ipynb berhasil dijalankan
- [ ] Flask dashboard berjalan tanpa error
- [ ] Prediction dashboard berfungsi dengan benar
- [ ] Combobox Model, Region & Category berfungsi dengan benar
- [ ] Model prediksi tersimpan dengan benar
- [ ] Visualisasi ditampilkan dengan benar
- [ ] Insights sudah didokumentasikan
- [ ] File sudah disimpan dan siap untuk presentasi