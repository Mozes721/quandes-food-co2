# quandes-food-co2

**DE:** Probeaufgabe für Quandes Food: Klimawirkung (kg CO₂e pro kg) von drei
Zutaten aus AGRIBALYSE 3.2 und der CONCITO Big Climate Database v1.2.

**EN:** Trial task for Quandes Food: climate impact (kg CO₂e per kg) of three
ingredients from AGRIBALYSE 3.2 and the CONCITO Big Climate Database v1.2.

[Deutsch](#deutsch) · [English](#english) · [Quellen / Sources](#quellen--sources)

## Ergebnis / Result

Ausgabe von / output of `python co2_table.py`:

| ingredient | database | product name | product code/ID | kg CO₂e per kg |
|---|---|---|---|---:|
| beef mince (raw) | AGRIBALYSE 3.2 | Bœuf, steak haché 15% MG, cru | 6254 | 35.700 |
| beef mince (raw) | CONCITO v1.2 (FR) | Beef, mince, 10-15% fat, raw | Ra00012 | 45.427 |
| red lentils (dried) | AGRIBALYSE 3.2 | Lentille corail, sèche | 20535 | 0.581 |
| red lentils (dried) | CONCITO v1.2 (FR) | Red lentils, dried | Ra00448 | 4.281 |
| passata (sieved tomatoes) | AGRIBALYSE 3.2 | Tomate, purée, appertisée | 20170 | 0.825 |
| passata (sieved tomatoes) | CONCITO v1.2 (FR) | Tomato, peeled, canned | Ra00361 | 0.864 |

---

## Deutsch

### Ausführen

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python co2_table.py
```

### Daten

| | AGRIBALYSE 3.2 | CONCITO Big Climate Database v1.2 |
|---|---|---|
| Datei | `data/Agribalyse_Synthese.csv` | `data/Version 1.2_DK_ENG_rev_18122025_0.xlsx` |
| Version | AGRIBALYSE® v3.2 [1], veröffentlicht November 2024; Hintergrunddaten: ecoinvent 3.9.1 und WFLDB 3.5 [7] | v1.2, veröffentlicht September 2024 [5]; Revision 18.12.2025 laut Dateiname |
| Lizenz | Licence Ouverte / Open Licence 2.0 [1, 3] | CC BY, ohne Versionsangabe [4] |
| Markt | Frankreich | Blatt „FR“ (Frankreich) |
| Systemgrenze | „du champ à l'assiette“ (vom Feld bis zum Teller) [1, 3] | bis zum Verkaufspunkt im Handel; Entsorgung der Verpackung ist eingeschlossen [5, S. 17–18] |
| Modellierung | unbekannt | konsequenziell [5, S. 21] |
| Bezugsjahr | unbekannt | gemischt: Erträge, Produktionsmengen und Handel 2018, übrige Daten 2011 [5, S. 20] |
| Klimaspalte | „Changement climatique“ | „Total kg CO2-eq/kg“ |
| Bezugsquelle | data.gouv.fr [3], verlinkt die ADEME-Datei [2]; byte-identisch (gleiche SHA-256) | CONCITO [6] |

Die CONCITO-Datei hat Blätter für mehrere Märkte. Das Skript nutzt „FR“,
damit beide Quellen den französischen Markt abbilden. Die Dateien in `data/`
werden nicht verändert.

### Produktauswahl

Jedes Produkt ist über einen festen Code ausgewählt; Name und Wert liest das
Skript aus der Datei. Passt ein Code auf null oder mehr als eine Zeile, bricht
es mit einer Fehlermeldung ab.

- **Rinderhack, roh:** AGRIBALYSE 6254 (15 % Fett; die Varianten mit 5, 10
  und 20 % haben denselben Wert), CONCITO Ra00012 (10–15 % Fett).
- **Rote Linsen, getrocknet:** in beiden Datenbanken direkt vorhanden.
- **Passata:** in keiner der beiden Datenbanken enthalten. Gewählt ist jeweils
  das nächstliegende nicht eingedickte Tomatenprodukt aus der Konserve.
  Tomatenmark (CONCITO Ra00368) ist konzentriert und daher ungeeignet.

### Warum die Werte abweichen und welche Quelle ich nehmen würde

AGRIBALYSE deckt mehr Phasen ab als CONCITO (bis zum Teller statt bis zum
Einzelhandel) und liefert trotzdem bei allen drei Zutaten niedrigere Werte.
Die Systemgrenze erklärt den Unterschied also nicht; er liegt in Methode und
Daten: CONCITO modelliert konsequenziell auf Basis von EXIOBASE (Basisjahr
2011) [5, S. 20–21] und rechnet die indirekte Landnutzungsänderung (iLUC) als
eigene Position ein. Beim Rinderhack macht diese iLUC-Position (8,70) fast
den ganzen Abstand (9,73) aus. Bei den Linsen ist iLUC dagegen klein (0,27);
dort liegt schon die Landwirtschaftsstufe von CONCITO (3,56) rund sechsmal
über dem gesamten AGRIBALYSE-Wert (0,58), woran genau, lässt sich aus den
Dateien nicht ablesen. Bei den Tomaten liegen die Werte nah beieinander,
beruhen aber auf verschiedenen Ersatzprodukten für Passata. Für Quandes Food
würde ich AGRIBALYSE als Hauptquelle nehmen: eindeutige Lizenz (Licence
Ouverte 2.0), und die Zubereitung ist je Produkt ausgewiesen (Spalte
„Préparation“), was zu Rezepten passt. CONCITO würde ich als Vergleich
zeigen, aber nicht mit AGRIBALYSE-Werten in einer Summe mischen.

Zahlen aus den beiden Dateien (kg CO₂e je kg, gerundet):

| Zutat | AGRIBALYSE gesamt | davon Landnutzungsänderung | CONCITO gesamt | davon Landwirtschaft | davon iLUC | übrige Stufen |
|---|---:|---:|---:|---:|---:|---:|
| Rinderhack | 35,70 | −0,06 | 45,43 | 38,73 | 8,70 | −2,00 |
| Rote Linsen | 0,58 | 0,02 | 4,28 | 3,56 | 0,27 | 0,44 |
| Tomaten | 0,83 | 0,00 | 0,86 | 0,30 | 0,02 | 0,55 |

AGRIBALYSE-Spalte „Changement climatique - émissions liées au changement
d'affectation des sols“; „übrige Stufen“ = CONCITO-Verarbeitung, Verpackung,
Transport und Handel.

### Was der KI-Agent falsch gemacht hat

Claude Code hat zuerst das dänische CONCITO-Blatt genommen, obwohl
AGRIBALYSE den französischen Markt abbildet; ich habe auf „FR“ umgestellt.
Das erste Skript war für die Aufgabe zu komplex; mit Regeln in
`.claude/CLAUDE.md` (ein Skript, unter 60 Zeilen, keine erfundenen Werte)
hat der Agent es vereinfacht. Außerdem meldete er, die Werte selbst gegen die
Rohdateien geprüft zu haben; das war eine Selbstprüfung, deshalb habe ich
alle Werte selbst kontrolliert. Beide Stände sind in der Git-Historie
getrennt: „Agent-Version (unverändert)“ und „Korrekturen an der
Agent-Version“.

### Selbst geprüft ✅

- ✅ Alle sechs Werte in den Originaldateien: Die AGRIBALYSE-Datei ist
  byte-identisch mit der CSV, die data.gouv.fr verlinkt [2, 3]; die drei
  CONCITO-Werte stimmen mit den FR-Einträgen auf thebigclimatedatabase.com
  überein [4].
- ✅ Lizenzen: Licence Ouverte 2.0 (data.gouv.fr [3]), „Licence: CC-BY“
  (thebigclimatedatabase.com [4])
- ✅ Systemgrenzen: „du champ à l'assiette“ (data.gouv.fr [3]);
  „cradle-to-gate … point of retail sale“ (Methodikbericht [5], S. 17)
- ✅ CONCITO: konsequenziell (S. 21), Basisjahr 2011, Erträge,
  Produktionsmengen und Handel 2018 (S. 20)

### Hinweise

- Produktnamen stehen wörtlich wie in der Quelle: AGRIBALYSE auf Französisch,
  CONCITO auf Englisch.
- Seit Dezember 2026 gibt es AGRIBALYSE 4.0 [7]; diese Auswertung nutzt wie
  in der Aufgabe vorgegeben Version 3.2.
- Die Werte sind auf drei Nachkommastellen gerundet; CONCITO zeigt online
  sechs (z. B. 45,426534 → 45,427). AGRIBALYSE hat in der Datei drei
  signifikante Stellen (35.7), „35.700“ ist also nicht genauer.

---

## English

### Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python co2_table.py
```

### Data

| | AGRIBALYSE 3.2 | CONCITO Big Climate Database v1.2 |
|---|---|---|
| File | `data/Agribalyse_Synthese.csv` | `data/Version 1.2_DK_ENG_rev_18122025_0.xlsx` |
| Version | AGRIBALYSE® v3.2 [1], released November 2024; background data: ecoinvent 3.9.1 and WFLDB 3.5 [7] | v1.2, published September 2024 [5]; revision 18 Dec 2025 per file name |
| Licence | Licence Ouverte / Open Licence 2.0 [1, 3] | CC BY, no version stated [4] |
| Market | France | sheet "FR" (France) |
| System boundary | "du champ à l'assiette" (field to plate) [1, 3] | up to the point of retail sale; packaging disposal is included [5, p. 17–18] |
| Modelling | unknown | consequential [5, p. 21] |
| Reference year | unknown | mixed: yields, production volumes and trade 2018, other data 2011 [5, p. 20] |
| Climate column | "Changement climatique" | "Total kg CO2-eq/kg" |
| Source | data.gouv.fr [3], which links the ADEME file [2]; byte-identical (same SHA-256) | CONCITO [6] |

The CONCITO workbook has one sheet per market. The script uses "FR" so that
both sources cover the French market. The files in `data/` are never
modified.

### Product selection

Each product is selected by a fixed code; the script reads its name and value
from the file. If a code matches zero rows or more than one, it stops with an
error.

- **Beef mince, raw:** AGRIBALYSE 6254 (15 % fat; the 5, 10 and 20 % variants
  have the same value), CONCITO Ra00012 (10–15 % fat).
- **Red lentils, dried:** a direct match in both databases.
- **Passata:** in neither database. Both rows use the closest unconcentrated
  canned tomato product. Tomato paste (CONCITO Ra00368) is concentrated, so it
  was not used.

### Why the values differ and which source I would use

AGRIBALYSE covers more stages than CONCITO (up to the plate instead of up to
retail) and still gives lower values for all three ingredients. So the
system boundary does not explain the gap; it lies in method and data: CONCITO
uses consequential modelling based on EXIOBASE (base year 2011)
[5, p. 20–21] and counts indirect land-use change (iLUC) as a separate item.
For beef mince, this iLUC item (8.70) accounts for almost the whole gap
(9.73). For lentils, iLUC is small (0.27); there, CONCITO's agriculture stage
alone (3.56) is about six times AGRIBALYSE's entire value (0.58), and the two
files do not show why. For tomatoes the values are close but rest on
different stand-in products for passata. For Quandes Food I would use
AGRIBALYSE as the main source: a clear licence (Licence Ouverte 2.0), and
preparation is stated per product (column "Préparation"), which suits
recipes. I would show CONCITO as a comparison, but not mix it with AGRIBALYSE
values in one sum.

Figures from the two files (kg CO₂e per kg, rounded):

| Ingredient | AGRIBALYSE total | of which land-use change | CONCITO total | of which agriculture | of which iLUC | other stages |
|---|---:|---:|---:|---:|---:|---:|
| Beef mince | 35.70 | −0.06 | 45.43 | 38.73 | 8.70 | −2.00 |
| Red lentils | 0.58 | 0.02 | 4.28 | 3.56 | 0.27 | 0.44 |
| Tomatoes | 0.83 | 0.00 | 0.86 | 0.30 | 0.02 | 0.55 |

AGRIBALYSE column "Changement climatique - émissions liées au changement
d'affectation des sols"; "other stages" = CONCITO's processing, packaging,
transport and retail.

### What the AI agent got wrong

Claude Code first used the Danish CONCITO sheet, although AGRIBALYSE covers
the French market; I switched it to "FR". The first script was too complex
for the task; with rules in `.claude/CLAUDE.md` (one script, under 60 lines,
no invented values) the agent simplified it. It also reported having checked
the values against the raw files itself; that was a self-check, so I checked
all values myself. Both states are separate in the git history: "Agent-Version
(unverändert)" and "Korrekturen an der Agent-Version".

### Checked myself ✅

- ✅ All six values in the original files: the AGRIBALYSE file is
  byte-identical to the CSV linked by data.gouv.fr [2, 3]; the three CONCITO
  values match the FR entries on thebigclimatedatabase.com [4].
- ✅ Licences: Licence Ouverte 2.0 (data.gouv.fr [3]), "Licence: CC-BY"
  (thebigclimatedatabase.com [4])
- ✅ System boundaries: "du champ à l'assiette" (data.gouv.fr [3]);
  "cradle-to-gate … point of retail sale" (methodology report [5], p. 17)
- ✅ CONCITO: consequential (p. 21), base year 2011, yields, production
  volumes and trade 2018 (p. 20)

### Notes

- Product names are verbatim from the source: French for AGRIBALYSE, English
  for CONCITO.
- AGRIBALYSE 4.0 was released in December 2026 [7]; this analysis uses
  version 3.2, as the task specifies.
- Values are rounded to three decimals; CONCITO shows six online (e.g.
  45.426534 → 45.427). AGRIBALYSE stores three significant digits (35.7), so
  "35.700" is not more precise.

---

## Quellen / Sources

1. ADEME, „AGRIBALYSE – Synthèse“ (Version, Lizenz, Systemgrenze / version,
   licence, system boundary):
   https://data.ademe.fr/datasets/agribalyse-31-synthese
2. ADEME, CSV-Datei / CSV file:
   https://data.ademe.fr/data-fair/api/v1/datasets/agribalyse-31-synthese/raw
3. data.gouv.fr, „AGRIBALYSE – Synthèse“ (Bezugsquelle, Lizenz,
   Systemgrenze / download page, licence, system boundary):
   https://www.data.gouv.fr/datasets/agribalyse-synthese
4. The Big Climate Database, FR-Einträge / FR entries (Lizenz / licence
   "CC-BY"): https://www.thebigclimatedatabase.com/activity/Ra00012-FR/,
   https://www.thebigclimatedatabase.com/activity/Ra00448-FR/,
   https://www.thebigclimatedatabase.com/activity/Ra00361-FR/
5. 2.-0 LCA consultants, *Methodology report*, September 2024:
   https://www.thebigclimatedatabase.com/static/core/pdfs/Methodology_report_the_big_CLIMATE_DATABASE_FINAL.pdf
6. CONCITO, Excel-Datei / Excel file:
   https://concito.dk/files/media/document/Version%201.2_DK_ENG_rev_18122025_0.xlsx
7. ADEME, „Database evolution“ (Versionshistorie / version history):
   https://doc.agribalyse.fr/documentation-en/contact-us-and-contribute/database-evolution

### Prüfsummen / Checksums (SHA-256)

```
0c85fdf1a257e27e7ea771789a2b973b8c2fe946aa2bc43a1fcc906c2f565cc4  data/Agribalyse_Synthese.csv
c747049139e10488ba09be4475cd1b92b9fb37d2b394d5e9f69e6936ec94c753  data/Version 1.2_DK_ENG_rev_18122025_0.xlsx
```
