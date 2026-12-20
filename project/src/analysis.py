import numpy as np
from load_data import project_path, load_data
from plots import draw


def mean(numbers):
    return sum(numbers) / len(numbers)


def by_group(rows, key):
    groups = {}
    for row in rows:
        name = row[key]
        if name not in groups:
            groups[name] = []
        groups[name].append(row["fuel"])

    averages = {}
    for name in sorted(groups):
        averages[name] = mean(groups[name])
    return averages


def numpy_stats(rows, mpg):
    values = np.array(mpg)
    above_average = values[values > values.mean()]
    pairs = []
    for row in rows:
        pairs.append([row["weight"], row["mpg"]])
    table = np.array(pairs)

    return [
        "NumPy (мили на галлон)",
        f"Форма массива — {values.shape}",
        f"Среднее — {values.mean():.2f}, максимум — {values.max()}",
        f"Выше среднего — {len(above_average)}",
        f"Форма таблицы (масса в фунтах, MPG) — {table.shape}",
        str(table[:3, :2])
    ]


def main():
    rows = load_data()
    mpg = []
    fuel = []
    weights = []
    for row in rows:
        # Перевод из миль на галлон США в литры на 100 км
        row["fuel"] = 235.21458 / row["mpg"]
        mpg.append(row["mpg"])
        fuel.append(row["fuel"])
        weights.append(row["weight"])

    regions = by_group(rows, "region")
    years = by_group(rows, "year")
    leader = max(regions, key=regions.get)
    diff = regions["США"] - regions["Япония"]

    lines = [
        f"Строк без заголовка — {len(rows)}",
        f"Средний пробег на галлон — {mean(mpg):.2f} миль",
        f"Средний расход — {mean(fuel):.2f} л/100 км",
        f"Наибольший средний расход — {leader}",
        f"Разница между США и Японией — {diff:.2f} л/100 км"
    ]
    lines.append("Расход по регионам, л/100 км")
    for region, value in regions.items():
        lines.append(f"{region} — {value:.2f}")

    lines.append("Расход по модельным годам, л/100 км")
    for year, value in years.items():
        lines.append(f"{year} — {value:.2f}")

    lines.extend(numpy_stats(rows, mpg))
    text = "\n".join(lines)
    print(text)
    (project_path / "results").mkdir(exist_ok=True)
    with open(project_path / "results/answers.txt", "w", encoding="utf-8") as file:
        print(text, file=file)

    draw(years, regions, mpg, weights)


if __name__ == "__main__":
    main()
