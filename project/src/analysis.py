from load_data import ROOT, load_data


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


def main():
    rows = load_data()
    for row in rows:
        # Перевод из миль на галлон США в литры на 100 км
        row["fuel"] = 235.21458 / row["mpg"]

    regions = by_group(rows, "region")
    leader = max(regions, key=regions.get)
    mpg = [row["mpg"] for row in rows]
    fuel = [row["fuel"] for row in rows]

    lines = [
        f"Строк без заголовка — {len(rows)}",
        f"Средний пробег на галлон — {mean(mpg):.2f} миль",
        f"Средний расход — {mean(fuel):.2f} л/100 км",
        f"Наибольший средний расход — {leader}",
    ]
    lines.append("Расход по регионам, л/100 км")
    for region, value in regions.items():
        lines.append(f"{region} — {value:.2f}")

    text = "\n".join(lines)
    print(text)


if __name__ == "__main__":
    main()
