# aufgabe2.py — Streamlit-Einführung: Session State (Klick-Zähler)

import streamlit as st

st.title("Aufgabe 2 — Klick-Zähler mit Session State")

# =============================================================================
# FALSCHER ANSATZ (auskommentiert)
# =============================================================================
# Bei diesem Ansatz wird die Variable `counter` JEDES MAL beim Skript-Rerun
# auf 0 zurückgesetzt. Beim Klick auf den Button wird zwar +1 gerechnet,
# aber beim nächsten Rerun ist counter wieder 0 → der Zähler bleibt bei 0 oder 1 stecken.
#
# counter = 0
# if st.button("Klick mich (falsch)"):
#     counter += 1
# st.write(f"Zähler: {counter}")   # zeigt immer 0 oder 1
# =============================================================================


# =============================================================================
# KORREKTER ANSATZ mit st.session_state
# =============================================================================
# st.session_state ist ein persistenter Speicher, der über Reruns hinweg
# bestehen bleibt. So bleibt der Zählerstand erhalten.

# Initialisierung: nur einmal, wenn der Schlüssel noch nicht existiert
if "counter" not in st.session_state:
    st.session_state.counter = 0

st.write("### Aktueller Zählerstand:")
st.metric(label="Klicks", value=st.session_state.counter)

# Zwei Spalten für die Buttons (besseres Layout)
col1, col2 = st.columns(2)

with col1:
    # Klick-Button: erhöht den Zähler um 1
    if st.button("Klick mich!", use_container_width=True):
        st.session_state.counter += 1

with col2:
    # Reset-Button: setzt den Zähler zurück auf 0
    if st.button("Reset", use_container_width=True):
        st.session_state.counter = 0

st.write("---")
st.caption(
    "Erklärung: Ohne `st.session_state` würde die Variable bei jedem Rerun "
    "auf 0 gesetzt werden. Mit Session State bleibt der Wert erhalten."
)