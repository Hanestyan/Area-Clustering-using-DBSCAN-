# 🌳 Spatial Clustering of Green Spaces (RTH) in Surabaya using DBSCAN & QGIS

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-DBSCAN-F7931E?logo=scikit-learn&logoColor=white)
![QGIS](https://img.shields.io/badge/QGIS-3.x-589632?logo=qgis&logoColor=white)
![OpenStreetMap](https://img.shields.io/badge/Data-OpenStreetMap-7EBC6F?logo=openstreetmap&logoColor=white)

GeoAI untuk menganalisis pola distribusi dan kesenjangan Ruang Terbuka Hijau (RTH) di Kota Surabaya menggunakan algoritma **DBSCAN (_Density-Based Spatial Clustering of Applications with Noise_)** dengan metrik jarak **Haversine**, serta visualisasi peta tematik menggunakan **QGIS**.

---

## 📌 Latar Belakang & Tujuan

Pertumbuhan perkotaan yang pesat di Kota Surabaya menuntut ketersediaan Ruang Terbuka Hijau (RTH) yang merata. Namun, persebaran taman kota sering kali terkonsentrasi di pusat kota.

Proyek ini bertujuan untuk:

1. Mengekstraksi data spasial taman/RTH di Kota Surabaya dari OpenStreetMap.
2. Mengelompokkan _hotspot_ kepadatan RTH menggunakan pendekatan _unsupervised machine learning_ (**DBSCAN**) yang sadar kelengkungan bumi (**Haversine Metric**).
3. Mendeteksi titik-titik RTH yang terisolasi (_noise_) di luar koridor kluster utama.
4. Menyajikan hasil analisis dalam bentuk peta tematik yang informatif menggunakan QGIS.

---

## 📂 Struktur Repositori

```text
├── data/
│   ├── rth_surabaya.csv               # Data mentah koordinat centroid RTH (hasil ekspor QGIS)
│   └── hasil_dbscan_rth_surabaya.csv  # Data hasil klasterisasi DBSCAN
├── script/
│   └── rth_cluster.py                 # Skrip Python DBSCAN (Haversine Metric)
├── output/
│   └── peta_tematik_rth_surabaya.png  # Hasil ekspor layout peta QGIS (opsional)
└── README.md                          # Dokumentasi proyek
```

---

## 🛠️ Tech Stack & Kebutuhan

- **QGIS Desktop (3.x)** + Plugin **QuickOSM**
- **Python 3.x**
- **Pustaka Python:** `pandas`, `numpy`, `scikit-learn`

Instalasi pustaka Python:

```bash
pip install pandas numpy scikit-learn
```

---

## 🚀 Alur Kerja (_Workflow_)

### 1. Akuisisi Data & Prapemrosesan (QGIS)

1. Buka QGIS dan aktifkan plugin **QuickOSM**.
2. Lakukan _Quick query_ dengan parameter:
   - **Key:** `leisure`
   - **Value:** `park`
   - **In:** `Surabaya`
3. Konversi _layer_ poligon taman menjadi titik tengah melalui **Vector → Geometry Tools → Centroids...**.
4. Ekspor _layer_ `Centroids` ke format CSV (`rth_surabaya.csv`) dengan CRS **`EPSG:4326 - WGS 84`** dan opsi _Layer Options_ → **`GEOMETRY = AS_XY`** (menghasilkan kolom `X` untuk _Longitude_ dan `Y` untuk _Latitude_).

### 2. Pemodelan _Spatial Clustering_ (Python)

Jalankan skrip `rth_cluster.py` untuk mengelompokkan titik RTH.

**Konsep Matematis Penting:**

- Algoritma konvensional seperti K-Means menggunakan jarak datar (_Euclidean_) yang menimbulkan distorsi pada koordinat geografis.
- Proyek ini menggunakan **Haversine Metric** dengan mengonversi derajat koordinat ke **Radian** terlebih dahulu:
  $$\epsilon_{\text{radian}} = \frac{\epsilon_{\text{km}}}{R_{\text{bumi}}} = \frac{1.2}{6371.0} \approx 0.00018835\text{ radian}$$

**Parameter DBSCAN yang Digunakan:**

- `epsilon_km = 1.2` — Radius pencarian ketetanggaan (1,2 km).
- `min_samples = 4` — Minimal jumlah titik RTH dalam radius 1,2 km untuk membentuk satu kluster _hotspot_.
- `algorithm = 'ball_tree'` & `metric = 'haversine'`.

Cara menjalankan skrip:

```bash
python script/rth_cluster.py
```

### 3. Visualisasi Peta Tematik (QGIS)

1. Impor kembali file `hasil_dbscan_rth_surabaya.csv` melalui **Layer → Add Layer → Add Delimited Text Layer...** (`X field = X`, `Y field = Y`, CRS `EPSG:4326`).
2. Tambahkan _basemap_ **OpenStreetMap** dari panel **Browser → XYZ Tiles**.
3. Pada **Layer Properties → Symbology**, ubah menjadi **Categorized** dengan **Value = `kategori_kluster`**, lalu klik **Classify**.
4. Berikan warna kontras untuk setiap **Kluster Hotspot** dan warna **hitam** untuk **`Noise / RTH Terisolasi`**.
5. Susun peta pada **Print Layout** lengkap dengan _grid_ koordinat tepi, legenda, skala batang, dan arah mata angin.

---

## 📊 Hasil Analisis (Ringkasan)

Dari total **253 titik RTH** yang berhasil diekstraksi di Kota Surabaya:

- **14 Kluster Hotspot (233 titik / 92,1%):** Terkonsentrasi kuat di koridor pusat kota serta kawasan permukiman padat di Surabaya Pusat, Timur, dan Selatan.
  - _Kluster terbesar:_ `Kluster Hotspot 1` (**71 titik**) dan `Kluster Hotspot 5` (**42 titik**).
- **Noise / RTH Terisolasi (20 titik / 7,9%):** Titik taman yang berada di luar radius 1,2 km dari kluster terdekat (tersebar di kawasan pinggiran barat, utara, dan tenggara).

> **Catatan:** Nomor urut kluster (`1` hingga `14`) merupakan identitas urutan pemindaian algoritma, bukan tingkatan kepadatan. Seluruh kluster memenuhi ambang batas kepadatan minimum yang sama (`min_samples = 4` dalam radius `1,2 km`).

---

## 📚 Sumber Data & Referensi

- **Dataset Spasial:** [OpenStreetMap Contributors](https://www.openstreetmap.org/) (diakses via QGIS QuickOSM Plugin, `leisure=park`).
- **Referensi Algoritma:** [Scikit-Learn DBSCAN Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.DBSCAN.html).
