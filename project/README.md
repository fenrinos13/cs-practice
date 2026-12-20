# Auto MPG • расход топлива

Автор — Костиков Владимир Андреевич, группа КН-3.

Как различается средний расход топлива у машин из США, Европы и Японии и как он менялся с 1970 по 1982 модельный год?

В [исходном CSV](data/source.csv) 398 записей. [Версия seaborn-data](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/mpg.csv) основана на [Auto MPG, UCI](https://archive.ics.uci.edu/dataset/9/auto+mpg). В расчётах участвуют регион origin, модельный год model_year, масса weight и пробег на галлон mpg. Пропуски мощности horsepower на расчёты не влияют.

## Запуск из папки проекта

Нужны Python 3 и pip. В терминале выполните

~~~sh
python -m pip install -r requirements.txt
python src/analysis.py
~~~

Программа выводит [ответы](results/answers.txt) и обновляет четыре графика. [Пять выводов](report.md) и [настройка DataLens](dashboard/README.md) вынесены отдельно. [Открыть дашборд без входа](https://datalens.yandex/o7jyyhjhg6co6) · [Скриншот](dashboard/dashboard.png)

![Расход по годам](charts/years.png)
![Расход по регионам](charts/regions.png)
![Распределение MPG](charts/hist.png)
![Масса и MPG](charts/scatter.png)

## К защите

MPG показывает, сколько миль машина проедет на галлоне топлива. Чем больше MPG, тем экономичнее автомобиль. Для каждой строки делим 235,21458 на MPG и только потом усредняем полученные литры на 100 км. Деление на среднее MPG дало бы другой результат.

В функции numpy_stats выражение values > values.mean() создаёт массив из 398 логических значений. Индексация values[values > values.mean()] с такой маской оставляет только значения выше среднего. Их 189. В таблице размером 398 × 2 первый столбец содержит массу, второй — MPG. Срез table[:3, :2] выбирает первые три строки и оба столбца.
