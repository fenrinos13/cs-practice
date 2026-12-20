import matplotlib.pyplot as plt
from load_data import project_path


def save(fig, ax, name, title, x, y):
    ax.set_title(title)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    fig.savefig(project_path / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw(years, regions, mpg, weights):
    (project_path / "charts").mkdir(exist_ok=True)
    unit = "Средний расход, л/100 км"

    fig, ax = plt.subplots()
    ax.plot(years.keys(), years.values(), marker="o")
    save(fig, ax, "years.png", "Расход топлива по годам", "Модельный год", unit)

    fig, ax = plt.subplots()
    ax.bar(regions.keys(), regions.values())
    ax.set_ylim(bottom=0)
    save(fig, ax, "regions.png", "Расход топлива по регионам", "Регион", unit)

    fig, ax = plt.subplots()
    ax.hist(mpg, bins=14, edgecolor="white")
    save(fig, ax, "hist.png", "Распределение пробега на галлон",
         "Миль на галлон США", "Число записей")

    fig, ax = plt.subplots()
    ax.scatter(weights, mpg, alpha=0.5)
    save(fig, ax, "scatter.png", "Масса автомобиля и пробег на галлон",
         "Масса, фунты", "Миль на галлон США")
