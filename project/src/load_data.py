import csv
from pathlib import Path

ROOT = Path(__file__).parent.parent
REGIONS = {"usa": "США", "europe": "Европа", "japan": "Япония"}


def load_data():
    rows = []
    with open(ROOT / "data/source.csv", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            rows.append({
                "year": 1900 + int(row["model_year"]),
                "region": REGIONS[row["origin"]],
                "mpg": float(row["mpg"]),
                "weight": int(row["weight"])
            })
    return rows
