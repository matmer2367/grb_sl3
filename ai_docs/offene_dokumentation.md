# Offene Dokumentation für KI-Assistenten

Stand: 2026-12-15. Dieses Dokument listet, was im Projekt noch fehlt, damit KI-Assistenten (z. B. Claude Code) sicher und schnell daran arbeiten können. Jeder Punkt hat eine Priorität (**hoch / mittel / niedrig**) und einen Vorschlag, was dokumentiert werden soll.

---

## 1. Spielablauf und Seitenstruktur (Priorität: hoch)

**Ist-Zustand:** `ai_docs/projektueberblick.md` beschreibt den groben Ablauf.

**Fehlt:**
- Vollständige Liste aller Seiten in `pages/page_data/` (aktuell 39 Dateien, inklusive `TEMPLATE.py`). Pro Seite: Prompt-ID, Zweck, Eingabe-Handler, Zusatzbedingungen (`extra_conditions`), Folgeseiten.
- Genaue Regeln für die Registrierung: `pages/__init__.py` findet Seiten automatisch über `pkgutil`. Dokumentieren, dass `module.initial_pr` genau eine Startseite setzen muss und dass `TEMPLATE` übersprungen wird.
- Erklärung des Prompt-Systems in `Prompt/`:
  - Was `Condition` und `Result` tun, und welche Flags es gibt (`conditionflags.py`, `resultflags.py`).
  - Wie `recieveInput.py` die Eingabe verarbeitet.
  - Was `PromptHandler.debug_mode` ändert.
- Hinweis zur Startreihenfolge in `main.py`: `prompt_ids` muss erweitert werden, wenn eine neue Seite hinzukommt (laut Kommentar im Code). Prüfen, ob das wirklich nötig ist, und das Ergebnis dokumentieren.

## 2. Speicherformat und Spielstand (Priorität: hoch)

**Ist-Zustand:** `functions.py` nutzt `save_data.yml` mit YAML und legt ein Backup `save_data.yml.bak` an. Der Spielstand wird in `localdata.py` in Listen gespeichert, deren Spalten über Konstanten wie `SCORE_C_TYPE_CODE` und `SCORE_R_LENGTH` angesprochen werden.

**Fehlt:**
- Vollständige Beschreibung des Schemas von `save_data.yml`: welche Schlüssel es gibt (z. B. `changed_unlockings`), welche Typen sie haben und was sie bedeuten.
- Erklärung des Spalten-Schemas in `localdata.py` (`C_`/`R_`-Konvention). Pro Tabelle: Spalten, Zeilenlänge, Bedeutung.
- Ablauf beim Laden und Speichern: wann gespeichert wird, was passiert, wenn die Datei fehlerhaft ist (Backup-Logik, Meldung „unreadable, loaded backup instead“).
- **Widerspruch klären:** `utils/IOLoaderClass.py` lädt und speichert JSON und hat `__dict__` als Methode definiert. Das kollidiert mit Pythons eingebautem `__dict__`-Attribut. Die Klasse wird im Projekt nicht genutzt (nur exportiert in `utils/__init__.py`). Dokumentieren, ob sie veraltet ist, und ob sie entfernt werden soll.
- Hinweis, dass `save_data.yml` Nutzerdaten sind und nie geändert oder committet werden soll.

## 3. Spieldaten in `gamedata/` (Priorität: hoch)

**Ist-Zustand:** Etwa 35 Dateien mit Waffen, Items, Teammates, Fahrzeugen, Unlock-Bedingungen, Settings, Regionen, Gegnertypen usw.

**Fehlt:**
- Übersicht, welche Datei welchen Datentyp definiert und wie sie zusammenhängt (z. B. `weapons.py` ↔ `weapon_types.py` ↔ `weapon_attachements.py`).
- Erklärung der Basistypen in `base_types.py` und `classes.py`.
- Beschreibung der Unlock-Mechanik: `unlocking_conditions.py`, `unlocking_types.py`, `unlocking_types_conversion_at_load.py`, `unlockings_scoretable_base.py`. Insbesondere: wie eine Bedingung zu einer Freischaltung führt.
- Erklärung von `settings.py` und `settings_menue_register.py`: wie neue Einstellungen registriert werden.
- Konvention für Enums/Konstanten (z. B. `weapon_states.py`, `setting_states.py`).

## 4. Hilfsskripte und veraltete Dateien (Priorität: mittel)

**Ist-Zustand:**
- `test.py` importiert `gamedata.task_manager` und `gamedata.tasktypes`. Beide Module existieren nicht mehr. Die Datei ist also kaputt.
- `subtools/` enthält mehrere Dateien mit ähnlichen Namen (`main.py`, `main_2.py`, `main_spec.py`, `main_spec_weapon_strength.py`) und Ein-/Ausgabedateien (`in.txt`, `in2.txt`, `out.txt`). Unklar, welche aktuell sind.
- `subtools/gbr_weapon_upgrade_list_generator/` ist ein Generator, der `yaml` nutzt.

**Fehlt:**
- Eine klare Aussage, welche Dateien aktiv sind und welche veraltet.
- Für jedes Skript in `subtools/`: Zweck, Aufruf, Ein- und Ausgabe.
- Entscheidung, ob `test.py` repariert, entfernt oder als Beispiel markiert wird.

## 5. Mods (Priorität: mittel)

**Ist-Zustand:** `mods/` enthält drei Ordner von externen Mods (u. a. „AnvilToolkit“, „Pre patch forge files for modding“) und `rdme.txt` mit dem Satz „These mods are essential so i would recommend them to install!“.

**Fehlt:**
- Was die Mods tun, und ob sie vom Spiel selbst benötigt werden oder nur für das Modding.
- Ob das Spiel ohne Mods läuft.
- Installationshinweis: welche Version und welche Quelle.
- Klarstellung, dass `mods/` nicht zum eigenen Quellcode gehört. Die Mod-Ordner sollten am besten nicht bearbeitet werden.

## 6. Start, Debug und Tests (Priorität: mittel)

**Ist-Zustand:** `gbr_sl_3.bat` startet `py main.py` in einem Konsolenfenster. `main.py` akzeptiert das Argument `deb` für den Debug-Modus.

**Fehlt:**
- Liste der Startargumente und was sie bewirken (`deb` und evtl. weitere).
- Welche Python-Version gebraucht wird (Code liegt bei 3.11, `__pycache__` enthält `cpython-311`).
- Abhängigkeiten: `yaml` (PyYAML) wird benutzt, aber es gibt keine `requirements.txt`. Anlegen oder dokumentieren.
- Ob es überhaupt Tests gibt. Aktuell nur das kaputte `test.py`. Dokumentieren, wie man das Spiel prüft (z. B. Start mit `deb`, manuelle Testpfade).

## 7. Konventionen und Code-Stil (Priorität: mittel)

**Fehlt:**
- Sprache: Kommentare und Ausgaben teils Deutsch, Code-Namen teils Englisch. Festlegen, was gilt.
- Namensschema für Seiten (`RMU_*`), Konstanten (`UPPER_CASE`), Dateinamen (gemischt: `recieveInput.py`, `IOLoaderClass.py`, `RessourcePrice.py`).
- Dateikodierung und Zeilenenden: Git meldet beim Commit CRLF-Warnungen. Festlegen, ob LF oder CRLF gilt (ggf. `.gitattributes`).
- Umgang mit `__pycache__`: ist jetzt per `.gitignore` ausgeschlossen.

## 8. Arbeitsregeln für KI-Assistenten (Priorität: hoch)

**Fehlt:**
- Was darf ohne Rückfrage geändert werden, und was nicht (insbesondere `save_data.yml`, `mods/`).
- Git-Workflow: Auf `main` nicht direkt committen, Branch anlegen. Commit-Nachrichten auf Deutsch oder Englisch? Wer pusht?
- Wie Änderungen geprüft werden sollen, bevor sie als fertig gelten.
- Verweis auf dieses Dokument und `projektueberblick.md` in einer Projekt-`CLAUDE.md`, damit Assistenten die Dateien automatisch finden. Eine solche Datei existiert derzeit nicht.

## 9. Bekannte Probleme (Priorität: mittel)

Zusammenfassung der im Dokument genannten Punkte, damit Assistenten sie nicht übersehen:
- `test.py` ist kaputt (fehlende Module).
- `utils/IOLoaderClass.py` ist vermutlich veraltet und kollidiert mit `__dict__`.
- `todo.txt` nennt offene Features: Speichern der Freischaltungen und Highscores in einer lokalen Datei sowie eine Rankings-Seite. Die Rankings-Seite `RMU_RANKINGS.py` existiert inzwischen. Prüfen, ob der Punkt erledigt ist.

---

## Vorschlag für die Reihenfolge

1. Punkte 1, 2, 3 und 8 (Seitenstruktur, Speicherformat, Spieldaten, Arbeitsregeln). Sie helfen einem Assistenten bei den meisten Aufgaben.
2. Punkt 9 (bekannte Probleme) und Punkt 4 (veraltete Dateien) klären, damit sie nicht als gültig angesehen werden.
3. Punkte 5, 6, 7 nach Bedarf.
