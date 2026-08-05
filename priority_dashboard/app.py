import time

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from data_generator import generate_raw_data
from scoring_engine import run_priority_pipeline, generate_insight, risk_level_label, economic_level_label

st.set_page_config(
    page_title="Industrial Regional Priority Intelligence Dashboard",
    page_icon="🏭",
    layout="wide",
)

# ---------------------------------------------------------------------------
# State: data "hidup" di session_state supaya bisa disimulasikan update-nya
# (Adaptive Priority Engine) tanpa reload dari awal.
# ---------------------------------------------------------------------------
if "seed" not in st.session_state:
    st.session_state.seed = 42
if "last_update" not in st.session_state:
    st.session_state.last_update = "Data awal (belum ada pembaruan)"


@st.cache_data(show_spinner=False)
def load_scored_data(seed: int) -> pd.DataFrame:
    raw = generate_raw_data(seed=seed)
    return run_priority_pipeline(raw)


df = load_scored_data(st.session_state.seed)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
st.sidebar.title("🏭 Pusdatin — Kemenperin")
st.sidebar.caption("Industrial Regional Priority Intelligence Dashboard")
st.sidebar.markdown("---")

region_filter = st.sidebar.multiselect(
    "Filter wilayah", options=sorted(df["region"].unique()), default=[]
)
min_priority = st.sidebar.slider("Minimum Priority Score", 0, 100, 0)

st.sidebar.markdown("---")
st.sidebar.subheader("⚡ Adaptive Priority Engine")
st.sidebar.caption(
    "Simulasikan masuknya data baru (respons IKI bertambah, SIINas ter-update, "
    "indikator makro berubah) — semua skor & ranking dihitung ulang otomatis."
)
if st.sidebar.button("🔄 Simulasikan Data Baru Masuk", use_container_width=True):
    st.session_state.seed += 1
    st.session_state.last_update = time.strftime("%H:%M:%S")
    st.cache_data.clear()
    st.rerun()

st.sidebar.caption(f"Update terakhir: {st.session_state.last_update}")
st.sidebar.caption("*(Catatan: data pada dashboard ini adalah data dummy untuk keperluan simulasi/prototipe.)*")

# ---------------------------------------------------------------------------
# Apply filters
# ---------------------------------------------------------------------------
df_filtered = df.copy()
if region_filter:
    df_filtered = df_filtered[df_filtered["region"].isin(region_filter)]
df_filtered = df_filtered[df_filtered["priority_score"] >= min_priority]

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.title("Industrial Regional Priority Intelligence Dashboard")
st.caption("Provinsi mana yang harus menjadi perhatian utama bulan ini?")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Provinsi Dipantau", len(df_filtered))
k2.metric("Rata-rata Risk Score", f"{df_filtered['risk_score'].mean():.1f}")
k3.metric("Rata-rata Data Confidence", f"{df_filtered['confidence_score'].mean():.1f}%")
k4.metric("Rata-rata Economic Impact", f"{df_filtered['economic_score'].mean():.1f}")

st.markdown("---")

# ---------------------------------------------------------------------------
# Peta + Bubble chart
# ---------------------------------------------------------------------------
col_map, col_bubble = st.columns([1.1, 1])

with col_map:
    st.subheader("📍 Peta Persebaran Prioritas Wilayah")
    fig_map = px.scatter_mapbox(
        df_filtered,
        lat="lat", lon="lon",
        size="priority_score",
        color="priority_score",
        color_continuous_scale="RdYlGn_r",
        hover_name="provinsi",
        hover_data={
            "lat": False, "lon": False,
            "risk_score": True, "confidence_score": True,
            "economic_score": True, "priority_score": True,
            "sektor_dominan": True,
        },
        size_max=32,
        zoom=3.2,
        center={"lat": -2.5, "lon": 117},
        mapbox_style="carto-positron",
        height=480,
    )
    fig_map.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    st.plotly_chart(fig_map, use_container_width=True)

with col_bubble:
    st.subheader("🎯 Risk vs Confidence vs Economic Impact")
    fig_bubble = px.scatter(
        df_filtered,
        x="risk_score", y="confidence_score",
        size="economic_score", color="priority_score",
        color_continuous_scale="RdYlGn_r",
        hover_name="provinsi",
        labels={
            "risk_score": "Industrial Risk Score",
            "confidence_score": "Data Confidence Score",
            "priority_score": "Priority Score",
        },
        height=480,
    )
    fig_bubble.update_layout(margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig_bubble, use_container_width=True)

st.markdown("---")

# ---------------------------------------------------------------------------
# Ranking table
# ---------------------------------------------------------------------------
st.subheader("🏆 Priority Ranking Nasional")

table = df_filtered.sort_values("rank")[[
    "rank", "provinsi", "sektor_dominan", "risk_score", "confidence_score",
    "economic_score", "priority_score", "priority_stars"
]].copy()
table["Risk Level"] = table["risk_score"].apply(risk_level_label)
table["Economic Level"] = table["economic_score"].apply(economic_level_label)
table["Priority"] = table["priority_stars"].apply(lambda s: "★" * int(s) + "☆" * (5 - int(s)))

table_display = table.rename(columns={
    "rank": "Rank", "provinsi": "Provinsi", "sektor_dominan": "Sektor Dominan",
    "risk_score": "Risk Score", "confidence_score": "Confidence (%)",
    "economic_score": "Economic Score", "priority_score": "Priority Score",
})[[
    "Rank", "Provinsi", "Sektor Dominan", "Risk Level", "Risk Score",
    "Confidence (%)", "Economic Level", "Economic Score", "Priority Score", "Priority"
]]

st.dataframe(table_display, use_container_width=True, hide_index=True, height=420)

st.markdown("---")

# ---------------------------------------------------------------------------
# Data Confidence detail + Insight
# ---------------------------------------------------------------------------
col_conf, col_insight = st.columns([1, 1])

with col_conf:
    st.subheader("🔍 Data Confidence Breakdown")
    pilihan_provinsi = st.selectbox("Pilih provinsi", options=df_filtered["provinsi"].tolist())
    row = df[df["provinsi"] == pilihan_provinsi].iloc[0]
    conf_detail = pd.DataFrame({
        "Indikator": ["Coverage", "Completeness", "Missing Value (invers)", "Consistency", "Timeliness", "Validasi"],
        "Nilai (%)": [
            row["coverage"], row["completeness"], 100 - row["missing_value_rate"],
            row["consistency"], row["timeliness"], row["validasi"],
        ],
    })
    fig_conf = px.bar(conf_detail, x="Nilai (%)", y="Indikator", orientation="h", range_x=[0, 100],
                       color="Nilai (%)", color_continuous_scale="Blues", height=320)
    fig_conf.update_layout(margin=dict(l=10, r=10, t=10, b=10), showlegend=False)
    st.plotly_chart(fig_conf, use_container_width=True)
    st.caption(f"Data Confidence Score **{pilihan_provinsi}**: **{row['confidence_score']}%**")

with col_insight:
    st.subheader("💡 Insight Otomatis")
    st.markdown(generate_insight(df_filtered if len(df_filtered) else df, top_n=3))

st.markdown("---")
st.caption(
    "Prototipe Industrial Regional Priority Intelligence Dashboard — dibangun dengan data dummy "
    "untuk keperluan proposal magang di Pusdatin, Kementerian Perindustrian RI."
)
