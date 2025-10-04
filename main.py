import pandas as pd
import streamlit as st

st.set_page_config(page_title="Výběr knih k maturitě", layout="wide")

st.title("Výběr knih k maturitní četbě")

# 🔹 Načtení CSV souboru
df = pd.read_csv("knihy.csv", sep=';', on_bad_lines='skip')

# 🔹 Vyčištění názvů sloupců (od mezery, BOM znaku apod.)
df.columns = df.columns.str.strip().str.replace("﻿", "")

# 🔹 Převedení sloupců na správné datové typy
if "Počet stran" in df.columns:
    df["Počet stran"] = pd.to_numeric(df["Počet stran"], errors="coerce")

# 🔹 Filtry
st.sidebar.header("🔍 Filtr knih")

obdobi = st.sidebar.selectbox(
    "Vyber období:",
    ["Všechna"] + sorted(df["Období"].dropna().unique().tolist())
)

zanr = st.sidebar.selectbox(
    "Vyber žánr:",
    ["Všechny"] + sorted(df["Žánr"].dropna().unique().tolist())
)

obtiznost = st.sidebar.selectbox(
    "Obtížnost čtení:",
    ["Všechny", 1, 2, 3]
)

min_strany, max_strany = st.sidebar.slider(
    "Rozsah počtu stran:",
    int(df["Počet stran"].min()),
    int(df["Počet stran"].max()),
    (int(df["Počet stran"].min()), int(df["Počet stran"].max()))
)


filtered_df = df.copy()

if obdobi != "Všechna":
    filtered_df = filtered_df[filtered_df["Období"] == obdobi]

if zanr != "Všechny":
    filtered_df = filtered_df[filtered_df["Žánr"] == zanr]

if obtiznost != "Všechny":
    filtered_df = filtered_df[filtered_df["Obtížnost"] == obtiznost]

filtered_df = filtered_df[
    (filtered_df["Počet stran"] >= min_strany) &
    (filtered_df["Počet stran"] <= max_strany)
]

# 🔹 Výsledná tabulka
st.subheader("")
st.dataframe(filtered_df, use_container_width=True)

# 🔹 Počet nalezených knih
st.caption(f"Nalezeno knih: {len(filtered_df)} z celkem {len(df)}")
