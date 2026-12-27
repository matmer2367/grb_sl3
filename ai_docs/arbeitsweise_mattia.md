# Arbeitsweise und Spielregeln (aus der Zusammenarbeit)

Dieses Dokument ersetzt die Punkte in `arbeitsregeln.md`, wo sie sich widersprechen (Branch, Attribution, Tests).

## Zusammenarbeit

- Mattia schreibt Deutsch, will kurze Antworten. Einzeiler sind oft mehrdeutig: sorgfältig lesen und sagen, wie man sie verstanden hat.
- Entscheidungsrelevante Themen per Rückfrage-Dialog (Q&A mit Auswahloptionen) klären, nicht als Textvorschlag.
- Braucht ein Befehl den Nutzer (Login, Bestätigung), sofort Bescheid geben und den genauen `! <befehl>` nennen.
- Spiellogik muss „wirklich Sinn ergeben“: Mattia argumentiert mit Realitätsnähe und Exploit-Sicherheit (z. B. endloses Investieren darf sich nicht lohnen).
- Commit/Push nur auf Anfrage. `rebel-story` nicht nach `main` mergen, bis Mattia es sagt.
- Commits enden mit `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`; PR-Texte mit der Zeile „🤖 Generated with [Claude Code](https://claude.com/claude-code)“.
- Persönliche Daten (E-Mail usw.) nie in Dokumente, Releases oder externe Anfragen schreiben.

## Spielstand und Tests (Sicherheit)

- Echte `save_data.yml`, `save_data.yml.bak` und `item_statistics.jsonl` (auch in `..\gbr_sl3_exe`) sind Nutzerdaten: nie schreiben, nie hochladen.
- Testen über `subtools/drive.py` (Sandbox, eigener Spielstand):
  - `python subtools/drive.py NAME --new`, dann `python subtools/drive.py NAME eingabe1 eingabe2 ...`
  - weitere Optionen: `--show`, `--undo`, `--history`, `--python`, `--end`
  - Neues Spiel bis zum Menü: `c 0 0 0 0 0 0 c`. Menü `1` = Stock Market; dort `h` = Legend, `s` = Stocks.
  - Nach jeder Sitzung `--end` und `item_statistics.jsonl` löschen.
- In-Memory-Skripte: `functions.save_localdata_to_file = lambda *a, **k: True`; für leeren Stand zusätzlich `functions.SAVE_FILE="nonexist.yml"` und `SAVE_BACKUP_FILE="nonexist.bak"` (`reset_save_data` löscht sonst echte Dateien). Vorher `functions.load_localdata_from_file()`, danach `sync_scores_with_scoretypes()` und `load_unlocking_table()`. Aufruf mit `PYTHONPATH=. python ...` im Projektordner, relative Pfade. Nie `import main` (startet die App).
- Echte Konsole nur in einer Wegwerfkopie (Temp-Ordner) mit gepiptem stdin; Kopie danach löschen.

## Build und Release

- `python build_exe.py` (PyInstaller, onefile) schreibt `..\gbr_sl3_exe\GBR_SL3.exe`, fasst Spielstände nicht an, braucht lange.
- Release: `gh release create vX --prerelease --target rebel-story ... ../gbr_sl3_exe/GBR_SL3.exe`. Nur die exe hochladen, keine Saves. Stand: `v0.1.5-beta`.
- Öffentliches Material (README, Release-Notes, exe-Titel „GBR SL3 DEVICE“): den Namen des realen Militärfunkgeräts nicht nennen und keine Cheat-/Debug-Befehle erwähnen.

## Spielregeln (Design)

- Die Hauptstory von Ghost Recon Breakpoint bleibt außen vor; eigene Stories nur auf persönlicher Ebene. Story-Texte zwingen den Spieler nicht. Regeltexte verraten keine kommenden Ereignisse.
- Rebellen dürfen ausnahmsweise weiblich sein. Nur zwei spielbare Charaktere teilen die Welt, der Spieler wechselt zwischen ihnen. Registrierte Waffen gehören nur dem aktuell gespielten Charakter.
- Konfiszieren: Anfänger = LB, Fortgeschrittene = BR. Sentinel = die Armee dahinter, Skell = Technik.
- LB wird nach jedem Report zurückgesetzt und schwankt, BR bleibt. Die Welt aktualisiert sich nach jedem Report und schwankt mit dem Score. Rebellen-Weltlevel 3: Amber Sky ist aktiv.
- In GBR muss immer eine Handfeuerwaffe (HDG) ausgerüstet sein.
- Spawn: neuer Operator oder Charakter vor dem Squad in SINKING COUNTRY; der Rebell zufällig in `rebel.REBEL_SPAWN_REGIONS`.
- Manöver der Giganten gegen Firmen (Exklusivvertrag: erzwungen oder freiwillig, Embargo) sind nur Gerüchte. Der Spieler erfährt den Grund nie sicher. Mögliche Status nicht spoilern (STATUS-Spalte auf der Stocks-Seite bleibt versteckt, solange keine Firma einen Status hat).
