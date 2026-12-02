"""Streamlit dashboard: Steel Circular Carbon.

Run:  streamlit run app/app.py   (from the repo root)
"""
import pathlib

import pandas as pd
import streamlit as st

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


@st.cache_data
def load(name):
    return pd.read_csv(DATA / name)


st.set_page_config(page_title="Steel Circular Carbon", layout="wide")
st.title("Steel Circular Carbon")
st.caption("Scrap, EAF, and the carbon cost of a tonne of steel. Sources: "
           "worldsteel, BIR, IRENA, Global Energy Monitor — see data/SOURCES.md. "
           "Scenario figures are illustrative calculations, not forecasts.")

intensity = load("route_intensity.csv")
routes = load("country_routes.csv")
prod = load("production.csv")
recycled = load("recycled_use.csv")
share = load("recycled_share.csv")
scen = load("scenarios.csv")
ind = load("indonesia.csv")
savings = load("scrap_savings.csv")

r25 = routes[routes["year"] == 2025].set_index("country")
c1, c2, c3, c4 = st.columns(4)
c1.metric("BF-BOF CO2 intensity", "2.34 t/t", "vs 0.69 t/t scrap-EAF")
c2.metric("China EAF share 2025", "10.6%", "world: 30.3%")
c3.metric("Recycled steel used / yr", "~630 Mt", "avoids ~950 Mt CO2")
c4.metric("China EAF 20% scenario", "~149 Mt CO2/yr saved", "illustrative")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Routes & carbon", "Scrap & recycling", "China & Indonesia", "Scenarios"])

with tab1:
    st.subheader("CO2 intensity by production route (t CO2 / t crude steel, 2024)")
    st.bar_chart(intensity.set_index("route")["co2_t_per_t_crude_steel"])
    st.dataframe(intensity, width="stretch")
    st.subheader("EAF share of crude steel, 2025 (%)")
    st.bar_chart(r25["eaf_pct"])
    st.dataframe(routes[routes["year"] == 2025], width="stretch")

with tab2:
    st.subheader("What one tonne of scrap avoids")
    st.dataframe(savings, width="stretch")
    st.subheader("Recycled share of crude steel production (%)")
    st.bar_chart(share[share["year"] == 2023].set_index("country")["recycled_share_pct"])
    st.dataframe(share, width="stretch")
    st.subheader("China recycled steel use (Mt)")
    china = recycled[(recycled["entity"] == "China")].copy()
    st.line_chart(china.set_index("year")["recycled_steel_use_mt"])
    st.dataframe(recycled, width="stretch")
    st.caption("2024 China figure is an analyst projection, flagged in the data.")

with tab3:
    st.subheader("Crude steel production (Mt)")
    st.line_chart(prod.set_index("year")[["china_mt", "india_mt", "japan_mt", "indonesia_mt"]])
    st.subheader("Indonesia at a glance")
    st.dataframe(ind, width="stretch")
    st.markdown(
        "- Indonesia: ~80% BF-BOF / ~20% EAF **production** (AEER 2025), "
        "but 42.5% EAF **capacity** and only 5.4% of planned expansion EAF (GEM).\n"
        "- China: 90 Mt scrap in 2016 → 220 Mt in 2020 → 227 Mt in 2025, "
        "yet only 23.6% of its crude output is recycled steel.")

with tab4:
    st.subheader("Illustrative EAF-share scenarios (constant crude output)")
    st.markdown("Swapping EAF share at worldsteel intensities "
                "(BF-BOF 2.34, scrap-EAF 0.69 t CO2/t). Not a forecast.")
    st.bar_chart(scen.set_index("scenario_label")["co2_saving_vs_baseline_mt"])
    st.dataframe(scen, width="stretch")
