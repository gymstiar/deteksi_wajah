
# 👁️ Deteksi Wajah & Emosi

Project Python untuk mendeteksi wajah dan membaca ekspresi emosi secara real-time menggunakan **OpenCV**, **MediaPipe**, dan **FER (Face Emotion Recognition)**.

---

## 🧩 Fitur

* 🔍 Deteksi wajah real-time menggunakan **MediaPipe Face Detection**
* 😊 Mendeteksi emosi (happy, sad, angry, surprise, neutral, dll.)
* 🎥 Bekerja langsung dengan kamera laptop/PC
* 🟦 Menampilkan bounding box pada wajah
* 📊 Menampilkan skor probabilitas emosi
* 💾 Support pengembangan lanjutan (notifikasi, logging, dll.)

---

# 🛠 1. Instalasi

## 1.1 Clone Repository

```bash
git clone https://github.com/gymstiar/deteksi_wajah.git
cd deteksi_wajah
```

---

## 1.2 Buat Virtual Environment (opsional tapi disarankan)

```bash
python -m venv venv
```

Aktifkan:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

---

## 1.3 Install Dependensi

Pastikan repository sudah memiliki `requirements.txt`.

Jika belum, gunakan:

```
opencv-python
numpy
fer
mediapipe
```

Install:

```bash
pip install -r requirements.txt
```

---

# ▶️ 2. Cara Menjalankan Program

Nama file utama misalnya: `deteksi_wajah.py`

Jalankan:

```bash
python deteksi_wajah.py
```

Kamera akan terbuka dan sistem akan:

* mendeteksi wajah
* memprediksi emosi
* menampilkan bounding box dan label

Tekan **Q** untuk keluar.

---


# ❗ 3. Troubleshooting

### Kamera tidak terbuka

✔ Kamera digunakan aplikasi lain
✔ Coba ubah index kamera → `cv2.VideoCapture(1)`

---

### Error: ModuleNotFoundError

Install ulang:

```bash
pip install opencv-python numpy mediapipe fer
```

---

### MediaPipe error saat import

Gunakan Python **3.8 – 3.11**

> MediaPipe belum stabil di Python 3.12

---

### FER tidak mendeteksi wajah

FER bekerja **lebih baik pada wajah yang jelas & cukup cahaya**.

---

# 📜 4. Lisensi

Bebas digunakan untuk proyek belajar, riset, dan pengembangan.

---

# 🎯 5. Selesai!

Sekarang kamu bisa menjalankan sistem:

* deteksi wajah
* analisis emosi real-time
* bounding box & label

