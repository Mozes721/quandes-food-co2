"""Compare kg CO2e per kg for three ingredients in AGRIBALYSE 3.2 and the
CONCITO Big Climate Database v1.2 (FR sheet). Run: python co2_table.py
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent / "data"

# (ingredient, AGRIBALYSE "Code AGB", CONCITO "ID_Ra")
# Neither database has passata, so both codes point to the closest
# unconcentrated canned tomato product.
INGREDIENTS = [
    ("beef mince (raw)", "6254", "Ra00012"),
    ("red lentils (dried)", "20535", "Ra00448"),
    ("passata (sieved tomatoes)", "20170", "Ra00361"),
]

agribalyse = pd.read_csv(
    DATA / "Agribalyse_Synthese.csv", dtype={"Code AGB": str}
)
concito = pd.read_excel(
    DATA / "Version 1.2_DK_ENG_rev_18122025_0.xlsx",
    sheet_name="FR",
    dtype={"ID_Ra": str},
)

# (database, table, code column, name column, kg CO2e per kg column)
SOURCES = [
    ("AGRIBALYSE 3.2", agribalyse,
     "Code AGB", "Nom du Produit en Français", "Changement climatique"),
    ("CONCITO v1.2 (FR)", concito,
     "ID_Ra", "Name", "Total kg CO2-eq/kg"),
]


def find_one(table, code_col, code):
    match = table[table[code_col] == code]
    if len(match) != 1:
        raise SystemExit(f"{code_col} {code!r}: {len(match)} rows, expected 1")
    return match.iloc[0]


rows = []
for ingredient, *codes in INGREDIENTS:
    for code, (database, table, code_col, name_col, co2e_col) in zip(
        codes, SOURCES
    ):
        row = find_one(table, code_col, code)
        rows.append([ingredient, database, row[name_col], code,
                     round(float(row[co2e_col]), 3)])

columns = ["ingredient", "database", "product name", "product code/ID",
           "kg CO2e per kg"]
print(pd.DataFrame(rows, columns=columns).to_string(index=False))
