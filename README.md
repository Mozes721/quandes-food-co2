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
| Systemgrenze | „du champ à l'assiette“ (vom Feld bis zum Teller) [1] | bis zum Verkaufspunkt im Handel; Entsorgung der Verpackung ist eingeschlossen [5, S. 17–18] |
| Modellierung | unbekannt | konsequenziell [5, S. 21] |
| Bezugsjahr | unbekannt | gemischt: Erträge, Produktionsmengen und Handel 2018, übrige Daten 2011 [5, S. 20] |
| Klimaspalte | „Changement climatique“ | „Total kg CO2-eq/kg“ |
| Bezugsquelle | ADEME [2], byte-identisch (gleiche SHA-256) | CONCITO [6] |

Die CONCITO-Datei hat Blätter für mehrere Märkte. Das Skript nutzt „FR“,
damit beide Quellen den französischen Markt abbilden. Die drei CONCITO-Werte
stimmen mit den FR-Einträgen auf thebigclimatedatabase.com überein [4]. Die
Dateien in `data/` werden nicht verändert.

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

### Einordnung

- Die Werte beider Datenbanken sind nicht direkt vergleichbar, weil sich
  Systemgrenzen und Methodik unterscheiden (siehe Tabelle „Daten“). CONCITO
  weist die indirekte Landnutzungsänderung (iLUC) als eigene Position aus.
  AGRIBALYSE 20170 enthält laut Spalte „Préparation“ ein Zubereitungsszenario
  (Mikrowelle).
- Produktnamen stehen wörtlich wie in der Quelle: AGRIBALYSE auf Französisch,
  CONCITO auf Englisch.
- Seit Dezember 2026 gibt es AGRIBALYSE 4.0 [7]; diese Auswertung nutzt wie
  in der Aufgabe vorgegeben Version 3.2.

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
| System boundary | "du champ à l'assiette" (field to plate) [1] | up to the point of retail sale; packaging disposal is included [5, p. 17–18] |
| Modelling | unknown | consequential [5, p. 21] |
| Reference year | unknown | mixed: yields, production volumes and trade 2018, other data 2011 [5, p. 20] |
| Climate column | "Changement climatique" | "Total kg CO2-eq/kg" |
| Source | ADEME [2], byte-identical (same SHA-256) | CONCITO [6] |

The CONCITO workbook has one sheet per market. The script uses "FR" so that
both sources cover the French market. The three CONCITO values match the FR
entries on thebigclimatedatabase.com [4]. The files in `data/` are never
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

### Interpretation

- The two databases' values are not directly comparable: system boundaries
  and methods differ (see the "Data" table). CONCITO reports indirect
  land-use change (iLUC) as a separate item. AGRIBALYSE 20170 includes a
  preparation scenario (microwave), per its "Préparation" column.
- Product names are verbatim from the source: French for AGRIBALYSE, English
  for CONCITO.
- AGRIBALYSE 4.0 was released in December 2026 [7]; this analysis uses
  version 3.2, as the task specifies.

---

## Quellen / Sources

1. ADEME, „AGRIBALYSE – Synthèse“ (Version, Lizenz, Systemgrenze / version,
   licence, system boundary):
   https://data.ademe.fr/datasets/agribalyse-31-synthese
2. ADEME, CSV-Datei / CSV file:
   https://data.ademe.fr/data-fair/api/v1/datasets/agribalyse-31-synthese/raw
3. data.gouv.fr, „AGRIBALYSE – Synthèse“:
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
