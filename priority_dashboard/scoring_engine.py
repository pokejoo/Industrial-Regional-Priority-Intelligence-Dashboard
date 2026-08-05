"""
Scoring Engine — implementasi 4 modul inti dari blueprint:
1. Industrial Risk Engine
2. Data Confidence Engine
3. Economic Impact Engine
4. Priority Ranking Engine

Semua skor dinormalisasi ke skala 0-100. Priority Score = Risk x Confidence x Economic Impact
(dalam bentuk proporsi 0-1), lalu di-scale ulang ke 0-100 dan dipetakan ke bintang 1-5.
"""

import numpy as np
import pandas as pd


def _minmax(series: pd.Series) -> pd.Series:
    lo, hi = series.min(), series.max()
    if hi - lo < 1e-9:
        return pd.Series(50.0, index=series.index)
    return (series - lo) / (hi - lo) * 100


def calc_risk_score(df: pd.DataFrame) -> pd.Series:
    """Semakin tinggi skor = semakin tinggi risiko penurunan kinerja industri."""
    iki_risk = 100 - _minmax(df["iki_subsektor"])              # IKI rendah -> risiko tinggi
    produksi_risk = 100 - _minmax(df["tren_produksi"])         # tren produksi turun -> risiko tinggi
    utilisasi_risk = 100 - _minmax(df["utilisasi"])            # utilisasi rendah -> risiko tinggi
    pertumbuhan_risk = 100 - _minmax(df["pertumbuhan_industri"])
    makro_risk = _minmax(df["makro_pressure"])                 # tekanan makro tinggi -> risiko tinggi

    weights = {
        "iki": 0.30, "produksi": 0.20, "utilisasi": 0.20,
        "pertumbuhan": 0.15, "makro": 0.15,
    }
    risk = (
        iki_risk * weights["iki"]
        + produksi_risk * weights["produksi"]
        + utilisasi_risk * weights["utilisasi"]
        + pertumbuhan_risk * weights["pertumbuhan"]
        + makro_risk * weights["makro"]
    )
    return risk.round(1)


def calc_confidence_score(df: pd.DataFrame) -> pd.Series:
    """Semakin tinggi skor = semakin bisa dipercaya hasil analisis pada wilayah tsb."""
    completeness_component = df["completeness"]
    coverage_component = df["coverage"]
    missing_component = 100 - df["missing_value_rate"] * (100 / df["missing_value_rate"].max()
                                                            if df["missing_value_rate"].max() > 0 else 1)
    missing_component = 100 - _minmax(df["missing_value_rate"])
    consistency_component = df["consistency"]
    timeliness_component = df["timeliness"]
    validasi_component = df["validasi"]

    weights = {
        "coverage": 0.20, "completeness": 0.20, "missing": 0.15,
        "consistency": 0.15, "timeliness": 0.15, "validasi": 0.15,
    }
    confidence = (
        coverage_component * weights["coverage"]
        + completeness_component * weights["completeness"]
        + missing_component * weights["missing"]
        + consistency_component * weights["consistency"]
        + timeliness_component * weights["timeliness"]
        + validasi_component * weights["validasi"]
    )
    return confidence.round(1)


def calc_economic_score(df: pd.DataFrame) -> pd.Series:
    """Semakin tinggi skor = semakin besar pengaruh wilayah terhadap industri nasional."""
    pdb_component = _minmax(df["pdb_share"])
    perusahaan_component = _minmax(df["jumlah_perusahaan"])
    tenaga_kerja_component = _minmax(df["tenaga_kerja"])
    produksi_component = _minmax(df["nilai_produksi_triliun"])
    ekspor_component = _minmax(df["nilai_ekspor_triliun"])
    strategis_component = df["sektor_strategis"].map({True: 100, False: 40})

    weights = {
        "pdb": 0.25, "perusahaan": 0.15, "tenaga_kerja": 0.15,
        "produksi": 0.20, "ekspor": 0.15, "strategis": 0.10,
    }
    economic = (
        pdb_component * weights["pdb"]
        + perusahaan_component * weights["perusahaan"]
        + tenaga_kerja_component * weights["tenaga_kerja"]
        + produksi_component * weights["produksi"]
        + ekspor_component * weights["ekspor"]
        + strategis_component * weights["strategis"]
    )
    return economic.round(1)


def _to_stars(priority_0_100: pd.Series) -> pd.Series:
    bins = [-1, 20, 40, 60, 80, 101]
    labels = [1, 2, 3, 4, 5]
    return pd.cut(priority_0_100, bins=bins, labels=labels).astype(int)


def run_priority_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    """Menjalankan seluruh pipeline: Risk -> Confidence -> Economic -> Priority Ranking."""
    out = df.copy()
    out["risk_score"] = calc_risk_score(out)
    out["confidence_score"] = calc_confidence_score(out)
    out["economic_score"] = calc_economic_score(out)

    # Priority Score = Risk x Confidence x Economic Impact (proporsi 0-1), di-scale ke 0-100
    priority_raw = (
        (out["risk_score"] / 100)
        * (out["confidence_score"] / 100)
        * (out["economic_score"] / 100)
    )
    # Rescale supaya sebaran memakai rentang 0-100 secara penuh (biar mudah dibaca)
    out["priority_score"] = _minmax(priority_raw).round(1)
    out["priority_stars"] = _to_stars(out["priority_score"])

    out["rank"] = out["priority_score"].rank(ascending=False, method="min").astype(int)
    out = out.sort_values("rank").reset_index(drop=True)
    return out


def risk_level_label(score: float) -> str:
    if score >= 66:
        return "Tinggi"
    if score >= 40:
        return "Sedang"
    return "Rendah"


def economic_level_label(score: float) -> str:
    if score >= 66:
        return "Sangat Tinggi"
    if score >= 40:
        return "Tinggi"
    if score >= 20:
        return "Sedang"
    return "Rendah"


def generate_insight(df_ranked: pd.DataFrame, top_n: int = 3) -> str:
    """Insight otomatis ala 'Provinsi mana yang harus jadi perhatian utama bulan ini?'"""
    top = df_ranked.head(top_n)
    lines = ["**Insight Prioritas Bulan Ini:**", ""]
    for _, r in top.iterrows():
        lines.append(
            f"- **{r['provinsi']}** (Rank #{int(r['rank'])}, {'★' * int(r['priority_stars'])}): "
            f"risiko {risk_level_label(r['risk_score']).lower()} ({r['risk_score']}), "
            f"tingkat kepercayaan data {r['confidence_score']}%, "
            f"dampak ekonomi {economic_level_label(r['economic_score']).lower()} — "
            f"sektor dominan {r['sektor_dominan']}."
        )

    # Cari kasus menarik: risiko tinggi tapi confidence rendah (butuh validasi data dulu)
    low_conf_high_risk = df_ranked[
        (df_ranked["risk_score"] >= 60) & (df_ranked["confidence_score"] < 55)
    ]
    if not low_conf_high_risk.empty:
        names = ", ".join(low_conf_high_risk["provinsi"].head(3).tolist())
        lines.append("")
        lines.append(
            f"⚠️ Perlu dicatat: **{names}** menunjukkan risiko tinggi namun tingkat kepercayaan "
            f"data masih rendah — sebelum dijadikan dasar keputusan, kualitas datanya perlu divalidasi ulang."
        )

    return "\n".join(lines)
