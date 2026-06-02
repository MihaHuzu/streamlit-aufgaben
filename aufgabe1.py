# aufgabe1.py — Streamlit-Einführung: Erste App & Rerun-Verständnis
# Hinweis zum Rerun-Prinzip:
# Streamlit führt das gesamte Skript JEDES MAL von oben nach unten neu aus,
# wenn der Nutzer mit einem Widget interagiert (z. B. Slider bewegen, Text eingeben, Button klicken).

import streamlit as st

# Titel der App
st.title("Meine erste Streamlit-App — Mihaela")

st.write("Willkommen! Diese App demonstriert das Rerun-Prinzip von Streamlit.")

# --- Widget 1: Text-Input ---
name = st.text_input("Wie heißt du?", value="")

# --- Widget 2: Slider ---
alter = st.slider("Wie alt bist du?", min_value=0, max_value=100, value=20)

st.write("---")

# --- Bedingte Ausgabe (if/else) ---
# Diese Ausgabe ändert sich JE NACH Widget-Zustand → der Rerun wird sichtbar.
if name == "":
    st.warning("Bitte gib zuerst deinen Namen ein.")
else:
    if alter < 18:
        st.info(f"Hallo {name}! Du bist noch minderjährig ({alter} Jahre).")
    elif alter < 65:
        st.success(f"Hallo {name}! Du bist {alter} Jahre alt — im Erwerbsalter.")
    else:
        st.success(f"Hallo {name}! Du bist {alter} Jahre alt — viel Lebenserfahrung! ")

st.write("---")
st.caption("Tipp: Bewege den Slider oder ändere den Namen — die Ausgabe oben aktualisiert sich automatisch, weil das Skript neu durchläuft.")