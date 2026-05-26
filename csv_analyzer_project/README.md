# CSV Analyzer Web App

Веб-приложение для загрузки и анализа CSV файлов.

## Возможности
- Загрузка CSV файлов
- Просмотр таблицы
- Базовая статистика
- Построение графиков
- Docker поддержка

## Запуск без Docker
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Запуск через Docker
```bash
docker build -t csv-analyzer .
docker run -p 8000:8000 csv-analyzer
```

## Использованные технологии
- FastAPI
- Pandas
- Matplotlib
- Jinja2
- Docker