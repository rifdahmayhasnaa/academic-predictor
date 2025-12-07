# 🎓 Sistem Prediksi Performa Akademik

**Pre-trained Random Forest Model - No CSV Upload Required**

## 📋 Deskripsi

Sistem prediksi performa akademik mahasiswa menggunakan algoritma Random Forest Regression. Model sudah **pre-trained** sehingga user hanya perlu **input data tunggal** tanpa perlu upload file CSV.

## 👥 Kelompok
- **Ega Nur Fawwaz** (2305110004)
- **Rifdah Mayhasna Nur Alayya** (2305110038)

**Mata Kuliah:** Sistem Cerdas  
**Prodi:** Teknik Komputer

---

## 🚀 Perubahan dari Versi Sebelumnya

### ❌ Versi Lama:
- User harus upload file CSV
- Model di-training setiap kali user upload data
- Proses lebih lama dan kompleks

### ✅ Versi Baru:
- **Tidak perlu upload CSV**
- Model sudah **pre-trained** otomatis saat aplikasi start
- User hanya **input 3 parameter** saja:
  - Jam belajar per hari (0-12 jam)
  - Jam tidur per hari (4-10 jam)
  - Persentase kehadiran (50-100%)
- Interface lebih **sederhana** dan **user-friendly**
- Mendapat **hasil prediksi instant**

---

## 📁 Struktur File

```
project/
├── app.py                      # Flask application (MODIFIED)
├── requirements.txt            # Dependencies
├── README.md                   # Documentation
├── static/
│   ├── css/
│   │   └── styles.css         # Styling (UPDATED)
│   └── js/
│       └── app.js             # Frontend logic (SIMPLIFIED)
└── templates/
    └── index.html             # Main page (REDESIGNED)
```

---

## 🔧 Cara Deploy ke PythonAnywhere

### 1️⃣ Persiapan

1. Buat akun di [PythonAnywhere](https://www.pythonanywhere.com/)
2. Login ke dashboard

### 2️⃣ Upload Files

**Opsi A: Via GitHub (Recommended)**

```bash
# Di PythonAnywhere Console:
cd ~
git clone https://github.com/USERNAME/REPO_NAME.git
cd REPO_NAME
```

**Opsi B: Upload Manual**

- Buka tab "Files"
- Upload semua file sesuai struktur di atas

### 3️⃣ Setup Virtual Environment

```bash
# Buat virtual environment
mkvirtualenv --python=/usr/bin/python3.10 myenv

# Aktifkan
workon myenv

# Install dependencies
pip install -r requirements.txt
```

### 4️⃣ Konfigurasi Web App

1. Buka tab **"Web"**
2. Klik **"Add a new web app"**
3. Pilih **"Manual configuration"**
4. Pilih **Python 3.10**

### 5️⃣ Edit WSGI Configuration

Klik link **WSGI configuration file**, hapus semua isi, ganti dengan:

```python
import sys
import os

# Path ke project directory
path = '/home/USERNAME/NAMA_FOLDER_PROJECT'
if path not in sys.path:
    sys.path.append(path)

# Set environment
os.environ['FLASK_APP'] = 'app.py'

from app import app as application
```

**⚠️ Ganti:**
- `USERNAME` dengan username PythonAnywhere Anda
- `NAMA_FOLDER_PROJECT` dengan nama folder project Anda

### 6️⃣ Set Virtual Environment

Di tab **"Web"**, bagian **"Virtualenv"**:

```
/home/USERNAME/.virtualenvs/myenv
```

### 7️⃣ Static Files

Bagian **"Static files"**, tambahkan:

| URL | Directory |
|-----|-----------|
| /static/ | /home/USERNAME/NAMA_FOLDER_PROJECT/static/ |

### 8️⃣ Reload & Test

1. Klik tombol **"Reload"** (hijau)
2. Buka URL: `https://USERNAME.pythonanywhere.com`

---

## 🎯 Cara Menggunakan Sistem

1. **Akses website** di browser
2. **Lihat status model** - model sudah siap digunakan
3. **Input data mahasiswa:**
   - Jam belajar per hari
   - Jam tidur per hari  
   - Persentase kehadiran
4. **Klik "Prediksi Skor Ujian"**
5. **Lihat hasil prediksi:**
   - Skor ujian (dari 55)
   - Grade (A/B/C/D/E)
   - Interpretasi hasil
   - Rekomendasi perbaikan

---

## 🤖 Tentang Model

### Algoritma
**Random Forest Regression** dengan konfigurasi:
- 100 decision trees
- Max depth: 10
- Min samples split: 5
- Min samples leaf: 2

### Dataset Training
Model di-training dengan **1000 data synthetic** yang realistic, dengan distribusi:
- Jam belajar: 1-12 jam (uniform distribution)
- Jam tidur: 4-10 jam (uniform distribution)
- Kehadiran: 50-100% (uniform distribution)
- Skor ujian: 15-55 (calculated based on weighted features + noise)

### Performa Model
- **R² Score:** ~0.95 (95% accuracy)
- **MAE:** ~2-3 points
- **RMSE:** ~3-4 points

### Feature Importance
1. **Jam Belajar** (~60-70%) - Paling berpengaruh
2. **Jam Tidur** (~20-25%) - Berpengaruh sedang
3. **Kehadiran** (~10-15%) - Berpengaruh kecil

---

## 🔍 Troubleshooting

### Error: Module not found
```bash
workon myenv
pip install -r requirements.txt
```

### Error: Permission denied
Pastikan path di WSGI config benar dan file `app.py` ada.

### Model tidak load
Check logs di **"Log files"** → **"Error log"**

### Static files tidak muncul
Pastikan path static files sudah benar di konfigurasi Web.

---

## 📝 Notes

- Model akan otomatis di-training setiap kali aplikasi restart
- Training hanya butuh **2-3 detik** 
- Tidak ada data user yang disimpan
- Prediksi bersifat **instant** dan **real-time**

---

## 📧 Contact

Jika ada pertanyaan atau masalah, hubungi:
- Ega Nur Fawwaz (2305110004)
- Rifdah Mayhasna Nur Alayya (2305110038)

---

## 📄 License

Project ini dibuat untuk keperluan akademik - Mata Kuliah Sistem Cerdas, Teknik Komputer.