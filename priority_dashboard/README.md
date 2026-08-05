# Industrial Regional Priority Intelligence Dashboard (Prototipe — Dummy Data)

Prototipe Python untuk gagasan magang di Pusdatin, Kementerian Perindustrian RI.
Mengimplementasikan konsep dari blueprint: Risk Scoring, Data Confidence, Economic Impact,
dan Priority Ranking untuk 34 provinsi, dengan simulasi **Adaptive Priority Engine**.

## Struktur

```
priority_dashboard/
├── provinces.py        # Referensi 34 provinsi (koordinat, sektor dominan)
├── data_generator.py   # Generator data dummy (IKI, SIINas, BPS, makro)
├── scoring_engine.py   # 4 engine: Risk, Data Confidence, Economic Impact, Priority Ranking
├── app.py               # Dashboard Streamlit (peta, ranking, insight otomatis)
└── requirements.txt
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
streamlit run app.py
```

Dashboard akan terbuka di `http://localhost:8501`.

## Yang Sudah Diimplementasikan

- **Data Generator** — mensimulasikan indikator IKI subsektor, tren produksi, utilisasi,
  pertumbuhan industri, tekanan makro, coverage/completeness/missing value/consistency/
  timeliness/validasi data, serta indikator dampak ekonomi (PDB share, jumlah perusahaan,
  tenaga kerja, nilai produksi & ekspor) untuk 34 provinsi.
- **Industrial Risk Engine** — skor risiko 0-100 dari 5 indikator terboboti.
- **Data Confidence Engine** — skor kepercayaan data 0-100 dari 6 indikator kualitas data.
- **Economic Impact Engine** — skor dampak ekonomi 0-100 dari 6 indikator.
- **Priority Ranking Engine** — `Priority Score = Risk x Confidence x Economic Impact`,
  di-rescale ke 0-100 dan dipetakan ke rating bintang 1-5.
- **Adaptive Priority Engine (simulasi)** — tombol "Simulasikan Data Baru Masuk" di sidebar
  meng-generate ulang data dummy (seed berubah) dan menghitung ulang semua skor secara
  real-time, sesuai konsep di Bab 9 blueprint.
- **Dashboard interaktif** — peta persebaran prioritas, bubble chart Risk vs Confidence vs
  Economic Impact, tabel ranking nasional, breakdown Data Confidence per provinsi, dan
  insight otomatis (termasuk deteksi kasus "risiko tinggi tapi confidence rendah").

## Catatan

- Semua angka di sini **dummy/simulasi**, dibuat dengan distribusi acak yang masuk akal
  (provinsi industri besar seperti Jawa Barat/Jawa Timur/DKI Jakarta diberi bobot dampak
  ekonomi & kelengkapan data yang lebih tinggi) — bukan data resmi Kemenperin/BPS.
- Bobot pada tiap engine (`scoring_engine.py`) masih asumsi awal dan sebaiknya
  didiskusikan/divalidasi lagi saat magang berdasarkan metodologi IKI yang sebenarnya.
- Peta memakai koordinat titik (bukan choropleth/poligon batas wilayah) supaya lebih
  stabil untuk prototipe — bisa di-upgrade ke choropleth GeoJSON provinsi resmi nanti.
- Untuk versi produksi, tinggal ganti `data_generator.py` dengan modul yang menarik data
  asli dari IKI, SIINas, BPS, dll., lalu struktur engine di `scoring_engine.py` tetap bisa dipakai.
