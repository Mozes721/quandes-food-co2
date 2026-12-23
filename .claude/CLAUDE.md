# Quandes Food – CO₂e trial task

## Context
Trial task for Quandes Projects e.V. (Quandes Food: recipes with traceable
climate and nutrition data). Compare kg CO₂e per kg for 3 ingredients from
two open databases. Reviewers must be able to read the script in 2 minutes.

## Data (in data/, never modify the .csv and .xlsx files; data/README.md documents them)
- Agribalyse_Synthese.csv: AGRIBALYSE 3.2, Licence Ouverte 2.0, France,
  field to plate. Climate column: "Changement climatique".
  Contains ~12,500 empty rows at the end; product codes are strings.
- Version 1.2_DK_ENG_rev_18122025_0.xlsx: CONCITO Big Climate Database v1.2,
  CC BY. Use the "FR" sheet so both sources cover the French market.

## Rules
- Keep it simple: one script, under 60 lines, no classes, no CLI options.
- Python 3 + pandas + openpyxl only.
- Select products by fixed code, read name and value from the file.
- Fail loudly if a code matches 0 or more than 1 row.
- Code and comments in English, README in German and English.
- Never invent values, years or licences. If unknown, write "unbekannt".
- Don't commit or push; I do that myself.

## Setup
pandas is not installed system-wide; use the local venv:
`python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`,
then `.venv/bin/python co2_table.py`.
For the flake8 hook in .claude/settings.json: `.venv/bin/pip install flake8`
(dev tool only, not in requirements.txt). Without it the hook is skipped.
