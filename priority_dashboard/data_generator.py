"""
Data Generator — membuat data dummy indikator industri per provinsi.
Meniru struktur sumber data di blueprint: IKI, SIINas, BPS, PMI, Inflasi, Kurs, Ekspor-Impor.

Setiap kali dipanggil dengan seed berbeda, data akan sedikit berubah — ini yang nanti
dipakai untuk simulasi "Adaptive Priority Engine" (data baru masuk -> skor ter-update).
"""

import numpy as np
import pandas as pd
from provinces import PROVINCES, STRATEGIC_SECTORS


def generate_raw_data(seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []

    for p in PROVINCES:
        is_major = p["provinsi"] in {
            "DKI Jakarta", "Jawa Barat", "Jawa Timur", "Jawa Tengah", "Banten",
            "Sumatera Utara", "Riau", "Kalimantan Timur"
        }
        # Provinsi "besar" cenderung dampak ekonomi lebih tinggi & data lebih lengkap,
        # tapi belum tentu risikonya rendah -- biar realistis & bervariasi.
        scale_boost = 1.0 + (0.9 if is_major else 0.0)

        # --- Industrial Risk indicators ---
        iki_subsektor = np.clip(rng.normal(52, 8), 30, 75)          # index, <50 = kontraksi
        tren_produksi = np.clip(rng.normal(2.5, 6), -15, 18)         # % growth
        utilisasi = np.clip(rng.normal(68, 12), 35, 95)              # % kapasitas terpakai
        pertumbuhan_industri = np.clip(rng.normal(3.0, 3.5), -8, 12) # % YoY
        makro_pressure = np.clip(rng.normal(50, 15), 10, 90)         # 0-100, makin tinggi makin menekan

        # --- Data Confidence indicators ---
        coverage = np.clip(rng.normal(80 if is_major else 65, 10), 30, 99)
        completeness = np.clip(rng.normal(85 if is_major else 70, 8), 35, 99)
        missing_value_rate = np.clip(rng.normal(8 if is_major else 18, 6), 0, 45)
        consistency = np.clip(rng.normal(82 if is_major else 68, 9), 30, 99)
        timeliness = np.clip(rng.normal(80 if is_major else 62, 11), 25, 99)
        validasi = np.clip(rng.normal(85 if is_major else 70, 8), 30, 99)

        # --- Economic Impact indicators ---
        pdb_share = np.clip(rng.normal(2.5 * scale_boost, 1.2), 0.1, 20)       # % kontribusi PDB industri nasional
        jumlah_perusahaan = int(np.clip(rng.normal(1200 * scale_boost, 500), 50, 8000))
        tenaga_kerja = int(np.clip(rng.normal(85000 * scale_boost, 40000), 2000, 600000))
        nilai_produksi_triliun = np.clip(rng.normal(25 * scale_boost, 15), 0.5, 200)
        nilai_ekspor_triliun = np.clip(rng.normal(8 * scale_boost, 6), 0, 80)
        sektor_strategis = p["sektor_dominan"] in STRATEGIC_SECTORS

        rows.append({
            "provinsi": p["provinsi"],
            "region": p["region"],
            "lat": p["lat"],
            "lon": p["lon"],
            "sektor_dominan": p["sektor_dominan"],
            "sektor_strategis": sektor_strategis,
            # risk
            "iki_subsektor": round(iki_subsektor, 1),
            "tren_produksi": round(tren_produksi, 2),
            "utilisasi": round(utilisasi, 1),
            "pertumbuhan_industri": round(pertumbuhan_industri, 2),
            "makro_pressure": round(makro_pressure, 1),
            # confidence
            "coverage": round(coverage, 1),
            "completeness": round(completeness, 1),
            "missing_value_rate": round(missing_value_rate, 1),
            "consistency": round(consistency, 1),
            "timeliness": round(timeliness, 1),
            "validasi": round(validasi, 1),
            # economic
            "pdb_share": round(pdb_share, 2),
            "jumlah_perusahaan": jumlah_perusahaan,
            "tenaga_kerja": tenaga_kerja,
            "nilai_produksi_triliun": round(nilai_produksi_triliun, 1),
            "nilai_ekspor_triliun": round(nilai_ekspor_triliun, 1),
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = generate_raw_data()
    df.to_csv("data/raw_indicators.csv", index=False)
    print(f"Generated {len(df)} provinces -> data/raw_indicators.csv")
    print(df.head())
