import csv
from pathlib import Path

project_path = Path(__file__).parent.parent
region_names = {"usa": "США", "europe": "Европа", "japan": "Япония"}


def load_data():
    path = project_path / "data/source.csv"
    rows = []
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["year"] = 1900 + int(row["model_year"])
            row["region"] = region_names[row["origin"]]
            row["mpg"] = float(row["mpg"])
            row["weight"] = int(row["weight"])
            rows.append(row)
    return rows
