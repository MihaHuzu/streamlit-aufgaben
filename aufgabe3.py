# aufgabe3.py — Streamlit-Einführung: Mini-Dashboard mit Layout & Caching
# Demonstriert: @st.cache_data, st.columns, st.metric, interaktiver Filter, st.dataframe

import streamlit as st
import pandas as pd

# Seitenkonfiguration (Titel im Browser-Tab, breite Darstellung)
st.set_page_config(page_title="Verkaufs-Dashboard", layout="wide")

st.title("IT-Verkaufs-Dashboard 2025")
st.write("Mini-Dashboard mit Filter, KPIs und gefilterter Tabelle.")


# =============================================================================
# DATEN LADEN MIT CACHING
# =============================================================================
# @st.cache_data sorgt dafür, dass die CSV-Datei nur EINMAL eingelesen wird.
# Bei jedem Rerun (z. B. wenn der Nutzer den Filter ändert) wird das
# Ergebnis aus dem Cache geholt, statt die Datei neu zu lesen.
@st.cache_data
def daten_laden(pfad: str) -> pd.DataFrame:
    df = pd.read_csv(pfad)
    # Umsatz als zusätzliche Spalte berechnen
    df["Umsatz"] = df["Menge"] * df["Einzelpreis"]
    # Datum als echten Datumstyp parsen
    df["Datum"] = pd.to_datetime(df["Datum"])
    return df


df = daten_laden("verkaufsdaten.csv")


# =============================================================================
# INTERAKTIVER FILTER (Sidebar)
# =============================================================================
st.sidebar.header("Filter")

# Filter nach Region
regionen = ["Alle"] + sorted(df["Region"].unique().tolist())
gewaehlte_region = st.sidebar.selectbox("Region wählen:", regionen)

# Filter nach Kategorie
kategorien = ["Alle"] + sorted(df["Kategorie"].unique().tolist())
gewaehlte_kategorie = st.sidebar.selectbox("Kategorie wählen:", kategorien)

# Filter anwenden
df_gefiltert = df.copy()
if gewaehlte_region != "Alle":
    df_gefiltert = df_gefiltert[df_gefiltert["Region"] == gewaehlte_region]
if gewaehlte_kategorie != "Alle":
    df_gefiltert = df_gefiltert[df_gefiltert["Kategorie"] == gewaehlte_kategorie]


# =============================================================================
# KPI-METRIKEN (2+ Spalten mit st.columns)
# =============================================================================
st.subheader("Kennzahlen")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Gesamt-Umsatz",
        value=f"{df_gefiltert['Umsatz'].sum():,.2f} €"
    )

with col2:
    st.metric(
        label="Durchschnitts-Umsatz pro Verkauf",
        value=f"{df_gefiltert['Umsatz'].mean():,.2f} €" if len(df_gefiltert) > 0 else "0,00 €"
    )

with col3:
    st.metric(
        label="Höchster Einzelumsatz",
        value=f"{df_gefiltert['Umsatz'].max():,.2f} €" if len(df_gefiltert) > 0 else "0,00 €"
    )

with col4:
    st.metric(
        label="Anzahl Verkäufe",
        value=len(df_gefiltert)
    )


# =============================================================================
# GEFILTERTE TABELLE
# =============================================================================
st.subheader("Gefilterte Daten")

if len(df_gefiltert) == 0:
    st.warning("Keine Daten für die gewählten Filter.")
else:
    st.dataframe(
        df_gefiltert.sort_values("Datum"),
        use_container_width=True,
        hide_index=True,
    )

st.caption(
    f"Aktuelle Auswahl: Region = **{gewaehlte_region}**, "
    f"Kategorie = **{gewaehlte_kategorie}** → "
    f"{len(df_gefiltert)} von {len(df)} Zeilen angezeigt."
)