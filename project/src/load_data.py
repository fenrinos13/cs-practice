import csv
from pathlib import Path

project_path = Path(__file__).parent.parent
region_names = {"usa": "США", "europe": "Европа", "japan": "Япония"}


def load_data():
    rows = []
    with open(project_path / "data/source.csv", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            rows.append({
                "year": 1900 + int(row["model_year"]),
                "region": region_names[row["origin"]],
                "mpg": float(row["mpg"]),
                "weight": int(row["weight"])
            })
    return rows
