# Eigene Firmen (Branch `own-firms`)

Vom Spieler gegründete Firmen, die einen Scoretyp farmen. Eigene Datenstruktur `localdata.own_firms` (kein Firmenindex, alte Saves bleiben gültig).

- Konstanten: `gamedata/own_firms.py` (alle Kinds fressen BR: CL Hunger/Kosten x1, CNTR x1.5/x1.3, TCH x3/x2, MED x3.5/x2.2; Kosten, Raten, Grenzen).
- Logik: `functions.py` Abschnitt "Own firms" (`kind_found`, `kind_feed`, `kind_shutdown`, `kind_tick`). `kind_tick` läuft pro Report nach `pay_dividends()`.
- Seite: `RMU_OWN_FIRMS` (Menüpunkt id 18 "[MY FIRMS]").
- Mechanik: Bedarf = Größe x 0.5 x Kind-Hunger BR/Report. Quellen: Lager (Spieler füttert) + gute Firmen, an denen der Spieler Anteile hält (Dividenden, je 25 % des Bedarfs). Startkapital (BR) deckt Lücken, hält aber nur am Leben (kein Wachstum). Voll gefüttert: +5 %/Report bis Cap (200, offshore 300). Unterversorgt: schrumpft bis Minimum 20. Produktion = Größe x 0.55 x Deckung x Anteil (offshore x1.2) per `add_score_surplus`. Ohne Input und Kapital im Minimum: 0 Output, Spieler legt still (Restkapital zurück).
- Offshore: nur mit existierender Offshore-Firma, 2.5x Gebühr, 2x Kapital.
- Börsen-Übernahme: gute Firma (Index >= 2, nicht von Skell gekauft) mit >= 80 % Anteilen (`own_stock_firms`, abgeleitet aus `localdata.shares`) erscheint unter MY FIRMS; `[E]` füttert BR (`grow_buyer`, 0.25 Wachstum pro BR). Unter 80 % sofort nicht mehr eigen, Wachstum bleibt.
- Offen: Spieleranteil fix 80 % (Mindestbesitz, Ertrag skaliert damit); TIPPS noch nicht ergänzt; Balancing ungetestet im echten Spiel.
