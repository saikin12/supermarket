# Sample Superstore - Exploratory Data Analysis (EDA)

Proyek ini berisi analisis data eksploratif (EDA) untuk dataset Sample Superstore menggunakan Python dan Jupyter Notebook.

## 📁 Struktur Folder

```
supermarket/
├── ANALISIS EDA.ipynb            # Notebook analisis EDA dasar
├── deep_analisis_cleaning.ipynb # Notebook analisis lanjutan
├── profit_prediction_model.ipynb # Notebook prediksi profit (ML)
├── app.py                     # Flask dashboard
├── templates/
│   └── index.html            # Template HTML dashboard
├── static/images/            # Folder untuk gambar visualisasi
├── profit_model.pkl          # Model prediksi (setelah running notebook)
├── scaler.pkl                # StandardScaler
├── label_encoders.pkl        # LabelEncoder
├── TODO.md                 # Daftar tahapan yang harus dilalui
├── requirements.txt        # Dependencies Python
├── data/
│   └── SampleSuperstore.csv  # Dataset
└── README.md              # Dokumentasi ini
```

## 📖 Keterangan File

| File | Deskripsi |
|------|-----------|
| `ANALISIS EDA.ipynb` | Analisis eksploratif dasar |
| `deep_analisis_cleaning.ipynb` | Analisis lanjutan: Data Cleaning, Univariat, Multivariat, Relasi Variabel |
| `profit_prediction_model.ipynb` | Model Machine Learning untuk prediksi profit |
| `app.py` | Flask application untuk dashboard |
| `templates/index.html` | Template HTML dashboard Bootstrap |
| `static/images/` | Folder gambar visualisasi |
| `profit_model.pkl` | Model Random Forest tersimpan |
| `scaler.pkl` | StandardScaler tersimpan |
| `label_encoders.pkl` | LabelEncoder tersimpan |

## 🔧 Prerequisites

- Python 3.8+
- Jupyter Notebook

## 📦 Instalasi

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Jalankan Jupyter Notebook:
```bash
jupyter notebook
```

3. Buka file `ANALISIS EDA.ipynb` dan jalankan semua cell secara berurutan.

## 📊 Output Analisis

Notebook ini menghasilkan:
- Statistik deskriptif dataset
- Visualisasi distribusi data numerik
- Heatmap korelasi
- Analisis berdasarkan Category, Region, Segment, Sub-Category
- Top 10 Kota dan State dengan Sales/Profit tertinggi
- Ringkasan insights

## 📊 Flask Dashboard

Jalankan dashboard dengan perintah:
```bash
python app.py
```

Buka browser: `http://127.0.0.1:5000`

### Fitur Dashboard:
- **Overview**: Total transaksi, sales, profit, profit margin
- **Distribution**: Histogram & boxplot variabel numerik
- **Correlation**: Heatmap korelasi & scatter plot
- **Category**: Sales & Profit by kategori
- **Region**: Sales & Profit by region
- **Segment**: Pie chart segment
- **Sub-Category**: Bar chart 17 sub-kategori
- **Geography**: Top 10 kota & state
- **Advanced**: Violin plot
- **Profit Analytics**: Combobox filter Region & Category untuk menampilkan profit real-time

## 🔮 Profit Prediction Model

Buka file `profit_prediction_model.ipynb` untuk melihat dan menjalankan model prediksi.

### Fitur:
- **Data Preparation**: Encoding kategorik, feature scaling
- **Model Evaluation**: 6 algoritma (Linear, Ridge, Lasso, Decision Tree, Random Forest, Gradient Boosting)
- **Metrics**: RMSE, MAE, R² Score
- **Feature Importance**: Identifikasi faktor paling berpengaruh
- **Cross Validation**: 5-fold CV untuk validasi model

### Model yang Dibandingkan:
| Model | R² Score |
|-------|----------|
| Random Forest | Tertinggi |
| Gradient Boosting | Tinggi |
| Decision Tree | Sedang |
| Linear/Ridge/Lasso | Rendah |

### File Model Tersimpan:
- `profit_model.pkl` - Model Random Forest
- `scaler.pkl` - StandardScaler
- `label_encoders.pkl` - LabelEncoder

## 🤖 Prediction Dashboard

Buka `http://127.0.0.1:5000/prediction` untuk mengakses halaman prediksi.

### Fitur:
- **Model Selection**: Pilih model (Random Forest, Gradient Boosting, Decision Tree, Linear Regression)
- **Category Selection**: Furniture, Office Supplies, Technology
- **Region Selection**: East, West, South, Central
- **Input Parameters**: Sales, Quantity, Discount, Segment, Ship Mode, Sub-Category
- **Predicted Profit**: Hasil prediksi profit real-time
- **Profit Chart**: Visualisasi profit berdasarkan region dan category

## 📝 Tahapan

Lihat file `TODO.md` untuk melihat tahapan lengkap yang harus dilalui.