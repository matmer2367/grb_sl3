# Markt, Firmen, Aktien und Scores

## Firmen (`gamedata/buyers.py`, `functions.py`)

- Käufer sind Firmen. Gute (z. B. Auroa Farmers' Co-op) zahlen mit LB, böse mit BR (`buyers.MORAL_SURCHARGE`, 10 %).
- Firmengröße sättigt Richtung 4× Startgröße. NEWGEN-Firmen sind auf 0,35× Skell gedeckelt.
- Skell/Sentinel (Index 0/1) wachsen autonom wie andere Firmen, schwanken (`GIANT_WOBBLE`), fallen zurück (`WORLD_DECAY`) und nie unter `GIANT_MIN_RATIO` (0,75× Start).
- Weltparameter: Score-Schwellen (`WORLD_LEVEL_TABLE`) werden zusätzlich mit `1/Firmengröße` skaliert (`functions.get_world_size_shifts`, Grenzen `WORLD_SHIFT_MIN/MAX`): Skell-Track ← Skell, Rebellen-Track ← Sentinel, Killer ← Mittel. Kein Wachstumsbonus aus der Welt (Firmen bestimmen die Welt, nicht umgekehrt).
- Nachfrage und Sättigung erholen sich pro Report (`recover_market_saturation`), Wachstum wird per `snapshot_buyer_growth` festgehalten.
- Marktseiten: Menü `1` = Stock Market; `h` = Legend (bester Käufer, wer kauft was, GOOD/EVIL), `s` = Stocks (alle Scores oben, MINE-Block). Hilfetexte schalten pro Ereignis frei. Leeres Enter lädt Marktseiten nicht neu.

## Aktien

- Kaufpreis steigt mit dem eigenen Anteil (Treppe), für alle Firmen. Kauf lässt Firmen nicht wachsen.
- Giganten: nur Minderheitsanteil (max. 49 %), pro Spieler max. 8 %; Dividende in BR.
- `get_payout(b)` = Dividende + Eigenwachstums-Rendite für den ganzen gehaltenen Anteil (nicht pro 1 %). Das Label `PAYOUT/REPORT` (`RMU_STOCKS.py`) sagt das nicht ausdrücklich; Hilfe in `RMU_STOCKS_HELP.py`.
- `buy_shares` zieht die Kosten direkt von den Score-Summen ab (kein Surplus). `sell_shares` verteilt den Erlös auf die Scores der Firma.
- Dividenden (`pay_dividends`) laufen erst nach dem Report-Snapshot und erscheinen deshalb im nächsten Report.

## Scores und Report-Ablauf

- Scores: `add_score_surplus(type, num, source="")` sammelt in `localdata.score_surpluses`, berechnete Scores (`IS_COMPUTED`, z. B. CV) werden ignoriert. Nur LB ist pro Runde gültig. Items haben gemischte Verkaufs-Scores (`items.C_SELL_SCOREPOINTS`, z. B. CNTR gibt auch TCH, CL, MED).
- Ablauf in `REGISTER_HEADSHOTS_CURRENT.handleOptionInput`: BR/MLK-Surplus → Snapshot (`scores_before`, `surpluses`, `sources`) → `reset_score_preound_valid` → `add_surpluses_to_scores` → `reset_score_surpluses` → `compute_scores` → … → `round_number += 1`, Markterholung, `pay_dividends` → `fill_sell_summary(scores_before, surpluses, sources)`.
- Quellen-Liste `functions.score_sources` (`(label, code, value)`, nicht gespeichert, nur Anzeige): `add_score_surplus` trägt sie bei gesetztem `source` ein, `reset_score_surpluses` leert sie. Labels: CONFISCATION, SOLD ITEMS / SOLD WEAPONS / MORAL BONUS / SHARES SOLD / PAYOUT / SKELL OFFER (je mit Firmenname), CQC KILLS, KILLS, KILLS / HEADSHOTS, OUTPOST CLEARED.
- `RMU_SELL_SUMMARY`: unter „SCORE EARNED“ je Score Unterzeilen pro Quelle. Rest = „RECALCULATED FROM OTHER SCORES“ (berechnete Scores) bzw. „OTHER (SHARE PURCHASES, EARLIER SESSION)“. Am Ende „SUM OF ALL SCORES (WITHOUT COMPUTED)“.

## Waffen-Aufsätze

- `gamedata/weapon_supported_attachements.py`: bei gleicher Stufe entscheidet die erste Zeile (strikt `<`). `SMG_VECTOR` hat die UMP-Upgrades mit je einem Visier pro Stufe. `SMG_VECTOR_QUANTUM` hat keine Zeilen (offene Frage: gleiche Upgrades?).

## Offene Punkte

- Balance, unentschieden: BR-Dividendenfaktor ×8 für Giganten, Wachstum junger Firmen, Preisaufschlag kleiner Firmen, Zeitpunkt der Verkaufserlöse, Firmengrößen-Deckel 4×.
- Optional: Label `PAYOUT/REPORT` klarer beschriften.
- Ideenliste (Drohnen-Effekte, Konsolenbreite, async Save, Tipp-Zeilen, `reroll_player_skin()` entfernen, `[SQUADS]`-Label, Skell-Übernahme und Käuferpreise, Regionsseiten-Footer) liegt bei einem anderen Agenten.
