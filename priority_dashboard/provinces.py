"""
Referensi 34 provinsi: koordinat (untuk peta) dan sektor industri dominan (dummy/asumsi).
"""

PROVINCES = [
    {"provinsi": "Aceh", "lat": 5.55, "lon": 95.32, "region": "Sumatera", "sektor_dominan": "Pertanian & Perkebunan"},
    {"provinsi": "Sumatera Utara", "lat": 3.59, "lon": 98.67, "region": "Sumatera", "sektor_dominan": "Kelapa Sawit & Karet"},
    {"provinsi": "Sumatera Barat", "lat": -0.95, "lon": 100.35, "region": "Sumatera", "sektor_dominan": "Makanan Olahan"},
    {"provinsi": "Riau", "lat": 0.51, "lon": 101.45, "region": "Sumatera", "sektor_dominan": "Pulp, Kertas & Sawit"},
    {"provinsi": "Kepulauan Riau", "lat": 0.92, "lon": 104.45, "region": "Sumatera", "sektor_dominan": "Elektronik & Perkapalan"},
    {"provinsi": "Jambi", "lat": -1.61, "lon": 103.61, "region": "Sumatera", "sektor_dominan": "Karet & Sawit"},
    {"provinsi": "Sumatera Selatan", "lat": -2.99, "lon": 104.76, "region": "Sumatera", "sektor_dominan": "Pupuk & Petrokimia"},
    {"provinsi": "Bangka Belitung", "lat": -2.13, "lon": 106.11, "region": "Sumatera", "sektor_dominan": "Timah"},
    {"provinsi": "Bengkulu", "lat": -3.80, "lon": 102.27, "region": "Sumatera", "sektor_dominan": "Agroindustri"},
    {"provinsi": "Lampung", "lat": -5.43, "lon": 105.27, "region": "Sumatera", "sektor_dominan": "Makanan & Minuman"},
    {"provinsi": "DKI Jakarta", "lat": -6.21, "lon": 106.85, "region": "Jawa", "sektor_dominan": "Kimia & Jasa Industri"},
    {"provinsi": "Jawa Barat", "lat": -6.91, "lon": 107.62, "region": "Jawa", "sektor_dominan": "Tekstil & Otomotif"},
    {"provinsi": "Banten", "lat": -6.12, "lon": 106.15, "region": "Jawa", "sektor_dominan": "Baja & Kimia"},
    {"provinsi": "Jawa Tengah", "lat": -6.97, "lon": 110.42, "region": "Jawa", "sektor_dominan": "Tekstil & Furnitur"},
    {"provinsi": "DI Yogyakarta", "lat": -7.80, "lon": 110.36, "region": "Jawa", "sektor_dominan": "Kerajinan & Kreatif"},
    {"provinsi": "Jawa Timur", "lat": -7.25, "lon": 112.75, "region": "Jawa", "sektor_dominan": "Makanan, Minuman & Kimia"},
    {"provinsi": "Bali", "lat": -8.65, "lon": 115.22, "region": "Bali-Nusra", "sektor_dominan": "Kerajinan & Pariwisata"},
    {"provinsi": "Nusa Tenggara Barat", "lat": -8.58, "lon": 116.12, "region": "Bali-Nusra", "sektor_dominan": "Pertambangan"},
    {"provinsi": "Nusa Tenggara Timur", "lat": -10.18, "lon": 123.61, "region": "Bali-Nusra", "sektor_dominan": "Agroindustri"},
    {"provinsi": "Kalimantan Barat", "lat": -0.03, "lon": 109.34, "region": "Kalimantan", "sektor_dominan": "Kelapa Sawit & Karet"},
    {"provinsi": "Kalimantan Tengah", "lat": -2.21, "lon": 113.92, "region": "Kalimantan", "sektor_dominan": "Sawit & Pertambangan"},
    {"provinsi": "Kalimantan Selatan", "lat": -3.32, "lon": 114.59, "region": "Kalimantan", "sektor_dominan": "Batu Bara"},
    {"provinsi": "Kalimantan Timur", "lat": -0.50, "lon": 117.15, "region": "Kalimantan", "sektor_dominan": "Migas & Pertambangan"},
    {"provinsi": "Kalimantan Utara", "lat": 2.83, "lon": 117.37, "region": "Kalimantan", "sektor_dominan": "Pertambangan"},
    {"provinsi": "Sulawesi Utara", "lat": 1.49, "lon": 124.85, "region": "Sulawesi", "sektor_dominan": "Kelapa & Perikanan"},
    {"provinsi": "Sulawesi Tengah", "lat": -0.90, "lon": 119.87, "region": "Sulawesi", "sektor_dominan": "Nikel & Smelter"},
    {"provinsi": "Sulawesi Selatan", "lat": -5.15, "lon": 119.43, "region": "Sulawesi", "sektor_dominan": "Semen & Pertanian"},
    {"provinsi": "Sulawesi Tenggara", "lat": -3.99, "lon": 122.51, "region": "Sulawesi", "sektor_dominan": "Nikel"},
    {"provinsi": "Gorontalo", "lat": 0.54, "lon": 123.06, "region": "Sulawesi", "sektor_dominan": "Agroindustri"},
    {"provinsi": "Sulawesi Barat", "lat": -2.68, "lon": 118.89, "region": "Sulawesi", "sektor_dominan": "Kelapa Sawit"},
    {"provinsi": "Maluku", "lat": -3.70, "lon": 128.18, "region": "Maluku-Papua", "sektor_dominan": "Perikanan"},
    {"provinsi": "Maluku Utara", "lat": 0.74, "lon": 127.57, "region": "Maluku-Papua", "sektor_dominan": "Nikel"},
    {"provinsi": "Papua", "lat": -2.53, "lon": 140.72, "region": "Maluku-Papua", "sektor_dominan": "Pertambangan"},
    {"provinsi": "Papua Barat", "lat": -0.86, "lon": 134.06, "region": "Maluku-Papua", "sektor_dominan": "Migas & Pertambangan"},
]

STRATEGIC_SECTORS = {"Migas & Pertambangan", "Nikel", "Nikel & Smelter", "Petrokimia & Pupuk",
                      "Baja & Kimia", "Batu Bara", "Timah", "Pupuk & Petrokimia"}
