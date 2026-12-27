# Arbeitsregeln für KI-Assistenten (Entwurf)

Stand: 2026-12-15 (teils überholt, siehe `arbeitsweise_mattia.md`). Entwurf zu Abschnitt 8 aus `offene_dokumentation.md`. Die Punkte unter „Offene Entscheidungen für Mattia“ sind noch nicht festgelegt. Bis dahin gilt der jeweils vorsichtigere Weg, der hier beschrieben ist.

---

## 1. Geschützte Dateien

- **`save_data.yml`** ist der Spielstand des Nutzers. Nicht ändern, nicht überschreiben, nicht löschen, nicht neu erzeugen. Zum Testen keine echte Datei verwenden. Falls ein Test den Spielstand braucht, eine Kopie in einem separaten Ordner nutzen.
- **`save_data.yml.bak`** gilt genauso wie `save_data.yml`.
- **`mods/`** enthält externe Mods und gehört nicht zum eigenen Quellcode. Keine Dateien in diesen Ordnern bearbeiten, verschieben oder löschen.
- **`ai_docs/`** ist Dokumentation. Änderungen dort nur, wenn Mattia sie verlangt.

Änderungen an anderen Dateien sind erlaubt, wenn die Aufgabe sie verlangt. Vor größeren Umbauten (z. B. Löschen oder Umbenennen ganzer Ordner) kurz nachfragen.

## 2. Git-Workflow

- **Nicht direkt auf `main` arbeiten.** Vor einer Änderung einen eigenen Branch anlegen. Der aktuelle Branch `zwischenstand-20261215-1713` enthält viele nicht committete Änderungen, deshalb nicht einfach darauf weiterarbeiten, ohne vorher zu fragen.
- **Vorhandene Änderungen nicht verwerfen.** Vor jedem Commit `git status` prüfen. Nur die Dateien stagen, die zur Aufgabe gehören. Kein `git add -A` und kein `git add .`, wenn fremde Änderungen offen sind.
- **Nichts Destruktives ohne Rückfrage:** kein `git reset --hard`, kein `git checkout --` auf fremde Änderungen, kein `git push --force`, kein Löschen von Branches.
- **Nicht committen und nicht pushen, solange Mattia es nicht ausdrücklich verlangt.**
- **Commit-Stil (Vorschlag):** kurze Betreffzeile im Imperativ, danach optional eine Liste mit Stichpunkten zu den Änderungen. Die letzten Commits zeigen bereits die Form „Zwischenstand: …“ mit Stichpunkten.
- **Attribution-Zeile:** Commits enden mit `Co-Authored-By: Claude Haiku 5.5 <noreply@anthropic.com>`, wie im Commit `603a26b`. Pull-Request-Beschreibungen enden mit der Zeile „🤖 Generated with [Claude Code](https://claude.com/claude-code)“.

## 3. Prüfschritte vor „fertig“

1. Python-Version prüfen. Der Code läuft laut Bestand auf Python 3.11 (`__pycache__` enthält `cpython-311`).
2. Abhängigkeiten prüfen. `yaml` (PyYAML) wird verwendet. Es gibt aktuell keine `requirements.txt`.
3. Das Spiel starten: `py main.py` (oder `gbr_sl_3.bat`). Mit dem Argument `deb` startet der Debug-Modus. Den geänderten Pfad im Spiel einmal durchspielen und auf Fehlermeldungen achten.
4. Den Spielstand nach dem Test unverändert lassen (siehe Abschnitt 1). Falls der Test `save_data.yml` berührt hat, den Vorgang melden und nichts weiter tun.
5. Die geänderten Dateien mit `git diff` ansehen. Keine ungewollten Änderungen (z. B. an `mods/`, `save_data.yml` oder `.gitignore`) übrig lassen.
6. **Hinweis zum fehlenden Test-Setup:** Es gibt keine automatischen Tests. Die einzige Datei `test.py` ist kaputt, weil sie die Module `gamedata.task_manager` und `gamedata.tasktypes` importiert, die nicht mehr existieren. Die Prüfung erfolgt deshalb manuell über den Spielstart und den betroffenen Spielpfad. Das muss im Ergebnis ausdrücklich genannt werden. Ein Test-Setup nicht selbst anlegen, solange Mattia es nicht verlangt.

## 4. Allgemeine Arbeitsweise

- Vor dem Ändern die betroffenen Dateien mit dem Read-Tool lesen.
- Keine neuen Dokumentations- oder README-Dateien anlegen, außer Mattia verlangt es.
- Bekannte Probleme aus Abschnitt 9 von `offene_dokumentation.md` nicht als gültig behandeln, ohne sie geprüft zu haben. Dazu zählen `test.py` und `utils/IOLoaderClass.py`.
- Bei Unsicherheit über Spielregeln oder Daten nachfragen, statt zu raten.

---

## Offene Entscheidungen für Mattia

1. **Sprache der Commit-Nachrichten:** Deutsch oder Englisch? Die bisherigen Commits mischen beides („Zwischenstand: Rankings-Seite …“ und „added remount weapon feat“).
2. **Push-Erlaubnis:** Darf ein Assistent eigenständig pushen, oder nur auf ausdrückliche Anweisung?
3. **Branch-Regel:** Soll für jede Aufgabe ein neuer Branch angelegt werden? Welches Namensschema gilt (z. B. `feat/…`, `fix/…` oder Datum)?
4. **`save_data.yml` im Repo:** Die Datei ist tracked und zeigt in `git status` eine Änderung, obwohl der Commit `603a26b` sagt, sie sei bewusst nicht committet. Soll sie aus dem Index entfernt werden (`git rm --cached`) und in `.gitignore` stehen?
5. **`mods/` im Repo:** Ist der Ordner tracked? Soll er ignoriert oder bewusst versioniert werden?
6. **Zeilenenden (CRLF/LF):** Soll eine `.gitattributes` angelegt werden, und welche Regel gilt? Aktuell gibt es keine `.gitattributes`.
7. **`test.py`:** Soll es repariert, entfernt oder als Beispiel markiert werden?
8. **Projekt-`CLAUDE.md`:** Soll eine angelegt werden, die auf `ai_docs/` verweist? Aktuell gibt es keine `CLAUDE.md` und keinen `.claude`-Ordner.
9. **Startargumente und Debug-Modus:** Ist `deb` das einzige Argument, oder gibt es weitere, die in den Prüfschritten erwähnt werden sollen?

Anzahl offener Entscheidungen: 9.
