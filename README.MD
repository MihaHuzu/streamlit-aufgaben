# Streamlit-Einführung — Aufgaben

Übungsaufgaben zum Streamlit-Skript (Kurs SWPM6 6AYWII 25/26).

## Inhalt

| Datei | Beschreibung |
|---|---|
| `aufgabe1.py` | Erste App mit Widgets und Rerun-Demo |
| `aufgabe2.py` | Klick-Zähler mit `st.session_state` (inkl. falscher Ansatz als Kommentar) |
| `aufgabe3.py` | Mini-Dashboard mit Caching, Spalten-Layout, Filter und gefilterter Tabelle |
| `verkaufsdaten.csv` | Datengrundlage für Aufgabe 3 |

## Ausführen

```bash
pip install streamlit pandas
streamlit run aufgabe1.py
```

## Reflexion (Aufgabe 4)

Streamlit würde ich wählen für ein internes Daten-Dashboard, z. B. um
Verkaufszahlen oder ABC-Analysen schnell für Kollegen visualisierbar zu machen —
dort zählt schnelle Entwicklung mehr als Performance oder ein eigenes UI.

Django oder FastAPI würde ich für eine öffentliche Web-Anwendung mit
Authentifizierung, Datenbank und REST-API wählen (z. B. einen Online-Shop oder
eine Buchungsplattform), weil Streamlit dafür nicht skaliert und keine
echte Multi-User-Architektur bietet.