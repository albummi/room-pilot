# AGENTS-MiniView.md – Spezifikation der geplanten Mini-Card "RoomPilot Mini"

Dies ist die Aufgabenbeschreibung für die **noch nicht entwickelte** zweite Karte. Zuerst `AGENTS.md` lesen: die Mini-Card nutzt dieselben Bausteine (Sprachen, Entitäten-Auswahl, Alarmlogik, Dialoge, Aktionen, Build). Stand: Entwurf, Anforderungen vom Nutzer, noch keine Zeile Code.

## 1. Ziel

Eine kompakte Raumkarte als **eigenes Custom Element** `roompilot-mini-card` (Editor `roompilot-mini-card-editor`), **in derselben Datei und demselben Repo** wie `roompilot-card` (eine Ressource, gemeinsame Hilfsfunktionen). Sie ersetzt die button-card-Vorlage `raum_button_template` des Nutzers (siehe 6).

## 2. Aussehen

- Ein **großes Raum-Icon in der Mitte, im Hintergrund**, das dem Raumlicht folgt: Farbe = Lichtfarbe (wie der Balken der Hauptkarte), Helligkeit/Deckkraft = Helligkeit des Lichts, aus = gedämpft.
- Darum herum kleine Icons, **alle nur sichtbar, wenn getriggert**:
  - rechts: Tür und Fenster (offen)
  - links: CO2 (nur bei Warn-/Alarmwert) und Person (Anwesenheit)
  - unten: Luftfeuchte (nur bei Grenzwert)
  - oben: Temperatur
- Kein Kartenhintergrund-Balken, Grundform wie die Vorlage: Seitenverhältnis etwa 3 : 1,7, Rundung wie die Hauptkarte.

## 3. Bedienung

- Tap-Aktionen **frei definierbar** (Tippen, Doppeltippen, Halten) für das große Icon und für jedes Mini-Icon.
- Mini-Icon ohne eigene Aktion: **wie das große Icon behandeln**. Wählbar sind außerdem `more-info`, `navigate`, `perform-action` usw. und **der Dialog der Karte** (wie bei Fenster/Türen in der Hauptkarte).
- Standard wie in der Vorlage: Tippen öffnet ein Menü/Popup des Raums, Halten navigiert zur Raumseite, Doppeltippen schaltet das Licht.

## 4. Konfiguration (Vorschlag, an die Hauptkarte angelehnt)

- Gleiche Schlüsselnamen wie in `AGENTS.md` Abschnitt 4 verwenden, damit Konfigurationen übernommen werden können: `area`, `<element>_source/_include/_exclude/_entity/_entities`, `openings_*`, `presence_*`, `co2_*`, `humidity_*`, `temp_*`, `light_*`, `*_tap_action`.
- Neu: pro Mini-Icon `<element>_show` (`when_active` Standard, `always`, `hidden`) und Grenzwerte als **Alarm-Trigger** wie in der Hauptkarte (`below`, `above`, `outside`, `true`, `false`) statt fester Schwellen. Standardwerte: Luftfeuchte ab 55 % sichtbar, ab 70 % blinkend; CO2 ab 1000 ppm.
- Raum-Icon, Name, Farben und Größen im Editor einstellbar.

## 5. Technische Vorgaben

- Eigenes Element in `src/roompilot-card.src.js`, Registrierung zusätzlich in der Kartenliste (`window.customCards`).
- Wiederverwenden (nicht kopieren): `lightRGB`, `cssColor`, `bindGestures`, `areaIds`/Entitäten-Erkennung, `_collect`, Alarm-Auswertung, Dialoge, `t()` und `setLang()`.
- Neue Texte **nur** über `translations/*.json` (alle vier Sprachen, gleiche Schlüssel); danach `python tools/build.py`.
- Performance wie die Hauptkarte: nur bei Änderung der eigenen Entitäten neu zeichnen (Watch-Liste), keine erzwungenen Layout-Lesezugriffe, Animationen nur mit `opacity`/`transform`.
- Editor: `ha-form` mit bedingten Feldern, Standardwerte vorausgefüllt und nicht gespeichert (wie `applyKeys` in der Hauptkarte).
- Tests: neue Szenen in `tools/harness.html`, neue Prüfungen in `tools/test.py`, Screenshots mit `tools/run.py`.

## 6. Vorlage, die ersetzt wird (button-card des Nutzers, Kurzfassung)

- `raum_button_template`: Licht-Entität als Variable `roomlight`, `color_type: icon`, Name aus, `aspect_ratio: 3/1.7`.
- `tap_action: fire-dom-event` mit `honeycomb_menu`: xy-Pad für Helligkeit (`brightness_step_pct`), Buttons aus `variables.buttons` (Icon aus der Entität, Farbe: Lichtfarbe, "playing" blau, "heat" orange), pro Button Tippen/Halten (`navigate` zu `#raum` möglich).
- `hold_action: navigate` zu `#<raum>`, `double_tap_action: toggle`.
- Kleine Zustandsanzeigen (nur wenn `window.innerWidth >= 768`): Anwesenheit (grüner Kreis mit Person), Luftfeuchte über 55 % (rotes Icon plus Wert) und über 70 % (blinkend, roter Hintergrund), Player "playing" (grüner Kreis mit Musik-Icon), Fenster offen (oranger Kreis), Tür offen (oranger Kreis).
- Die Mini-Card soll diese Anzeigen ohne Template-Code können. Das Honeycomb-Menü ist **nicht** Teil der ersten Version (Ersatz: Dialog der Karte oder `fire-dom-event` für browser_mod).

## 7. Offene Fragen an den Nutzer vor dem Bau

1. Soll das Licht per Helligkeits-Regler (xy-Pad wie in der Vorlage) bedienbar sein oder reichen Tippen/Halten/Doppeltippen?
2. Breite und Höhe: feste Größe oder Seitenverhältnis wie in der Vorlage?
3. Soll die Mini-Card dieselben Alarmanzeigen (ganze Karte, Text) bekommen?
