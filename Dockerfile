# Используем официальный образ Python
FROM python:3.13-slim

# Устанавливаем переменные окружения
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_SYSTEM_PYTHON=1

# Устанавливаем uv
RUN pip install uv

# Устанавливаем рабочую директорию
WORKDIR /rag

# Копируем файлы зависимостей
COPY pyproject.toml uv.lock* ./

# Устанавливаем зависимости через uv
RUN uv sync

# Копируем остальные файлы приложения
COPY . .

# Открываем порт
EXPOSE 8000

# Команда для запуска приложения через uv
CMD ["uv", "run", "uvicorn", "rag.web:app", "--host", "0.0.0.0", "--port", "8000"]