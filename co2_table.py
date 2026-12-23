"""Print the climate impact (kg CO2e per kg) of three ingredients from
AGRIBALYSE 3.2 and the CONCITO Big Climate Database v1.2.

Run with: python co2_table.py
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
AGRIBALYSE_FILE = DATA_DIR / "Agribalyse_Synthese.csv"
CONCITO_FILE = DATA_DIR / "Version 1.2_DK_ENG_rev_18122025_0.xlsx"
CONCITO_SHEET = "DK"  # the workbook also has GB, NL, FR and ES sheets

# Which source record stands for each ingredient. Only the product codes are
# fixed here; names and CO2e values are read from the files.
INGREDIENTS = [
    # ingredient, AGRIBALYSE "Code AGB", CONCITO "ID_Ra"
    ("beef mince (raw)", "6254", "Ra00012"),
    # 6254: "Bœuf, steak haché 15% MG, cru"
    #       (the 5/10/20% fat variants have the same value)
    # Ra00012: "Beef, mince, 10-15% fat, raw"
    ("red lentils (dried)", "20535", "Ra00448"),
    # 20535: "Lentille corail, sèche"; Ra00448: "Red lentils, dried"
    ("passata (sieved tomatoes)", "20170", "Ra00361"),
    # Neither database has passata, so use the closest unconcentrated
    # canned tomato product.
    # 20170: "Tomate, purée, appertisée"; Ra00361: "Tomato, peeled, canned"
]

CO2E = "kg CO2e per kg"
COLUMNS = ["ingredient", "database", "product name", "product code/ID", CO2E]


def load_sources():
    """Return one (database, table, code col, name col, CO2e col) per source.

    AGRIBALYSE "Changement climatique" is kg CO2 eq per kg of product.
    """
    agribalyse = pd.read_csv(AGRIBALYSE_FILE, dtype={"Code AGB": str})
    concito = pd.read_excel(
        CONCITO_FILE, sheet_name=CONCITO_SHEET, dtype={"ID_Ra": str}
    )
    return [
        ("AGRIBALYSE 3.2", agribalyse,
         "Code AGB", "Nom du Produit en Français", "Changement climatique"),
        (f"CONCITO v1.2 ({CONCITO_SHEET})", concito,
         "ID_Ra", "Name", "Total kg CO2-eq/kg"),
    ]


def lookup(table, code_col, code, name_col, co2e_col, database):
    match = table[table[code_col] == code]
    if len(match) != 1:
        raise SystemExit(
            f"{database}: expected 1 row with {code_col} = {code!r}, "
            f"found {len(match)}"
        )
    row = match.iloc[0]
    return row[name_col], float(row[co2e_col])


def main() -> None:
    sources = load_sources()
    rows = []
    for ingredient, *codes in INGREDIENTS:
        for code, source in zip(codes, sources):
            database, table, code_col, name_col, co2e_col = source
            name, co2e = lookup(
                table, code_col, code, name_col, co2e_col, database
            )
            rows.append([ingredient, database, name, code, co2e])
    result = pd.DataFrame(rows, columns=COLUMNS)

    # Left-align text, right-align the number under its header.
    formatters = {}
    for col in COLUMNS[:-1]:
        width = max(len(col), result[col].str.len().max())
        formatters[col] = f"{{:<{width}}}".format
    formatters[CO2E] = f"{{:>{len(CO2E)}.3f}}".format
    print(result.to_string(index=False, justify="left", formatters=formatters))


if __name__ == "__main__":
    main()
