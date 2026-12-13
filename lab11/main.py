import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.rcParams.update({
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#a5b4c4", "axes.axisbelow": True,
    "grid.color": "#e1e8ef", "axes.titleweight": "bold",
    "axes.titlepad": 12, "axes.labelpad": 8, "text.color": "#162f49",
    "axes.labelcolor": "#334c64", "xtick.color": "#334c64", "ytick.color": "#334c64",
})


def library(ax):
    ax.plot(days, visitors, marker="o", linewidth=2.5, markersize=7, color="#2159a5")
    ax.set(title="Посещения библиотеки за неделю", xlabel="День недели",
           ylabel="Посетители, чел.", ylim=(0, 85))
    ax.grid()


def electives(ax):
    bars = ax.bar(courses, students, width=0.64, color="#087e79")
    ax.bar_label(bars, padding=4)
    ax.set(title="Запись на факультативы", xlabel="Факультатив",
           ylabel="Студенты, чел.", ylim=(0, 40))
    ax.grid(axis="y")


def save(fig, filename):
    fig.tight_layout(pad=1.5)
    fig.savefig(charts / filename, dpi=160)
    plt.close(fig)


fig, ax = plt.subplots(figsize=(8, 4.5))
library(ax)
save(fig, "01_library.png")

fig, ax = plt.subplots(figsize=(8, 4.5))
electives(ax)
save(fig, "02_courses.png")

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.hist(travel_minutes, bins=6, color="#2159a5", edgecolor="white", linewidth=1.5)
ax.set(title="Время на дорогу до университета", xlabel="Время, мин", ylabel="Число студентов")
ax.grid(axis="y")
save(fig, "03_travel_time.png")

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter(study_hours, test_score, s=70, alpha=0.7, color="#087e79")
ax.set(title="Подготовка и результат теста", xlabel="Подготовка, часы", ylabel="Баллы")
ax.grid(axis="y")
save(fig, "04_study_score.png")

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
library(axes[0])
electives(axes[1])
fig.suptitle("Данные студенческого кампуса", fontsize=16, fontweight="bold")
save(fig, "05_two_panels.png")
