# Projektüberblick – GBR SL3

Ein Konsolenspiel in Python. Start: `py main.py` (oder `gbr_sl_3.bat`, öffnet ein Konsolenfenster).
Optional: Argument `deb` aktiviert den Debug-Modus.

## Wichtige Ordner

| Ordner | Inhalt |
|---|---|
| `main.py` | Einstiegspunkt. Baut die Prompt-Liste aus `pages.console_prompts` und startet den `PromptHandler`. |
| `pages/` | Seiten des Spiels. `page_data/` enthält je eine Datei pro Seite (z. B. `RMU_MENUE.py`, `RMU_RANKINGS.py`). `pages/__init__.py` registriert sie. |
| `gamedata/` | Spieldaten und Typen: Waffen, Items, Teammates, Fahrzeuge, Unlock-Bedingungen, Settings. |
| `Prompt/` | Eingabe- und Prompt-Logik (`prompting.py`, `userInput/`, `console_prompt/`). |
| `utils/` | Hilfsfunktionen, z. B. Datei-Loader (`IOLoaderClass.py`) und Preisberechnung. |
| `mods/` | Heruntergeladene Mods (nicht Teil des Quellcodes). |
| `subtools/` | Einmalige Hilfsskripte (Generatoren, Auswertungen). Nicht Teil des Spiels. |

## Dateien auf Wurzelebene

- `functions.py` – gemeinsame Spielfunktionen.
- `localdata.py` – lokale Daten.
- `save_data.yml` – Spielstand des Nutzers. Nicht ändern oder committen.
- `todo.txt` – offene Punkte (Speichern der Freischaltungen und Highscores, Rankings-Seite).

## Ablauf

1. `main.py` lädt die Seiten aus `pages.console_prompts`.
2. Jede Seite hat eine Prompt-ID, einen Anzeigetext (`cons_prompt`), einen Eingabe-Handler (`input_handler`) und optionale Zusatzbedingungen.
3. `PromptHandler` zeigt die aktuelle Seite an und wechselt anhand der Eingabe zur nächsten.
4. Neue Seite: Datei in `pages/page_data/` anlegen, in `pages/__init__.py` registrieren.
