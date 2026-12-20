import pandas as pd
from src.dataframe_reporter import DataFrameReporter

# Создаём тестовый датафрейм
data = pd.DataFrame({
    'name': ['Alex', 'John', 'Alex', 'Mike'],
    'age': [25, 30, 25, None],
    'salary': [3000, 4000, 3000, 5000]
})

# Создаём объект класса
reporter = DataFrameReporter()

# Формируем отчёт
reporter.show_report(data, 'Мой первый отчёт')