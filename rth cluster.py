import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN

# 1. Load dataset hasil ekspor QGIS
df = pd.read_csv('C:\\Users\\Hanestyan\\Documents\\qgis\\final project\\rth_surabaya.csv')

# Pastikan tidak ada data koordinat yang kosong (NaN)
df = df.dropna(subset=['X', 'Y']).copy()

# 2. Siapkan array koordinat [Latitude (Y), Longitude (X)] -> konversi ke Radian
coords = df[['Y', 'X']].to_numpy()
coords_radians = np.radians(coords)

# 3. Konfigurasi Parameter Spasial DBSCAN
earth_radius_km = 6371.0
epsilon_km = 1.2  # Radius pencarian kluster: 1.2 km
epsilon_radians = epsilon_km / earth_radius_km
min_pts = 4       # Minimal ada 4 RTH dalam radius 1.2 km untuk disebut kluster padat

# 4. Eksekusi Algoritma DBSCAN dengan Haversine Metric
db = DBSCAN(eps=epsilon_radians, min_samples=min_pts, algorithm='ball_tree', metric='haversine')
df['cluster_id'] = db.fit_predict(coords_radians)

# 5. Tambah keterangan kategori yang mudah dibaca untuk QGIS
df['kategori_kluster'] = df['cluster_id'].apply(
    lambda x: 'Noise / RTH Terisolasi' if x == -1 else f'Kluster Hotspot {x + 1}'
)

# Cek ringkasan hasil di terminal
print("Distribusi Kluster RTH Surabaya:")
print(df['kategori_kluster'].value_counts())

# 6. Simpan hasil akhir ke CSV baru untuk divisualisasikan di QGIS
df.to_csv('hasil_dbscan_rth_surabaya.csv', index=False)
print("\nBerhasil! File 'hasil_dbscan_rth_surabaya.csv' siap dimasukkan ke QGIS.")