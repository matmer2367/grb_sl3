# Design-Zwischenstand: Firmenwirtschaft (Entwurf, nicht implementiert)

Stand: 2026-12-27. Branch `rebel-story`. **Es wurde kein Code geändert.** Mattia hält die Umsetzung für zu riskant, solange das Gesamtbild fehlt. Dieses Dokument hält den Stand der Diskussion fest. Niemand soll daraus ungefragt etwas implementieren.

## Ist-Zustand (aus dem Code, geprüft)

- **Aktienkurs** = `get_firm_size × STOCK_PRICE_SCALE (10) × (1 + wobble)`. Wobble ±`STOCK_WOBBLE` (0,10), deterministisch per Seed `stock-{runde}-{firma}`. Der Kurs hängt nicht vom Anteil des Spielers ab.
- **Kaufpreis pro 1 %** = `Kurs/100 × (1 + SHARE_STAIR (3,0) × (Anteil/100)²)`. Verkauf mit `SHARE_SPREAD` (0,10) Abschlag. Bezahlt wird in Scores (`share_scores`).
- **Firmengröße** = Basisgröße × Wachstumsratio. Wachstum aus bezahlten Lieferungen (`buyer_growth`, `grow_by_delivery`), Sättigung bei `SIZE_SATURATION` (4,0).
- **Autonomes Wachstum** (`snapshot_buyer_growth`): Jede aktive Firma ab Index 2 mit Anteil < 100 % wächst pro Report um `(1 − Anteil) × AUTONOMOUS_GROWTH (0,03) × Größe`. Es gibt **keine** Prüfung auf Nachfrage oder Versorgung.
- **Nachfrage** (`get_demand_factor`): fester `category_factor` × Wobble 0,85–1,15 × Wachstumsdruck × Konkurrenzfaktor × Sonderfälle. Sie steigt nicht dauerhaft, auch bei Skell/TCH nicht.
- **Sättigung** (`market_saturation`, `book_market_sale`): Bezahlte Lieferungen senken Preis und Wachstumsbeitrag. Erholung halbiert pro Report (`SATURATION_RECOVERY` 0,5).
- **Versorgung zwischen Firmen:** Nur ein Flag (`has_substitute_supplier`, `is_substitute_supplier`, `firm_supplied`). Es gibt keine Mengen- und Preisflüsse. Firmen fragen nur Kategorien nach, sie haben **kein** Output-Produkt.
- **Währung** sind überall Scores.

## Idee (Wunsch von Mattia)

1. **Autonomes Wachstum nur bei Versorgung.** Eine hohe Nachfrage ist der Wunsch zu wachsen. Wird sie durch Lieferungen gesättigt, sinkt der Preis und die Firma wächst. Heute wächst sie pauschal.
2. **Unsichtbarer Endverbraucher:** Eine versteckte Firma mit eigener Nachfragekurve für bestimmte Score-Typen, ähnlich Skell/TCH. Sie ist nicht handelbar und nicht auf der Stocks-Seite sichtbar.
3. **Produktionsmodell:** Eine Firma nimmt ein Set an Score-Typen als Input, der Output ist mehr wert. Mit dem Plus reinvestiert sie in sich selbst (Wachstum = Gewinn × Reinvestquote).
4. **Firmen versorgen sich gegenseitig:** Die Nachfrage nach dem Output einer Firma kann von anderen Firmen kommen.
5. **Spieler kauft von Firmen**, nur mit Score-Punkten (keine Items): Er zahlt mit den Input-Scores der Firma und erhält deren Output-Scores. Kurs = Wert(Input) / Wert(Output) × Nachfragefaktor × (1 − Spread). Sättigung wie beim Verkauf, damit es keine Endlosschleife gibt. Die gelieferten Inputs zählen als Lieferung und lassen die Firma wachsen.

## Offene Entscheidungen

- Rolle des Endverbrauchers: nur Nachfragequelle, oder kauft er selbst vom Spieler?
- Eine echte unsichtbare Firma verschiebt `NEWGEN_FIRST` (= `BASE_COUNT`). Das bricht Firmen-IDs in alten Spielständen. Sie müsste aus Stocks, Übernahmen und Raids gefiltert werden. Alternative: ein reines Nachfragemodell ohne Firmeneintrag.
- Ein Produkt-Set pro Firma oder Mengen pro Produkt.
- Wertschöpfungsrate und Reinvestquote: pauschal oder pro Firma.
- Krise bei fehlender Abnahme?
- Zahlung beim Kauf: nur Inputs der Firma (Empfehlung) oder auch BR/LB.

## Empfohlener erster Schritt (falls später gewünscht)

Das autonome Wachstum an `firm_supplied` koppeln, graduell abnehmend statt hart aus. Das braucht keine neuen Datenstrukturen, keine neue Firma und keine neue Seite. Alle anderen Teile sind davon unabhängig und können danach einzeln entschieden werden.

## Relevante Stellen

- `functions.py`: `snapshot_buyer_growth`, `grow_buyer`, `grow_by_delivery`, `book_market_sale`, `get_demand_factor`, `get_saturation_factor`, `get_stock_price`, `get_share_price`, `firm_crisis_roll`, `has_substitute_supplier`.
- `gamedata/buyers.py`: Firmendaten, Konstanten, `YIELD_POLICY`, `interests()`, `rebuild()`.
