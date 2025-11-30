# Performance Report Prototype

Простой CLI-скрипт для формирования отчёта `performance` по нескольким CSV-файлам.

### Установка

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Запуск

```
python main.py --files data/example.csv --report performance
```

### Тесты

Предпочитаю запускать тесты с помощью pytest (он устанавливает правильные пути импорта).

```bash
# from project root
.venv/bin/python -m pytest -q
```

