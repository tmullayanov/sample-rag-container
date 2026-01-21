# Container RAG

Simple RAG Application powered by FastAPI and Chroma.

This app works with GigaChat Embeddings and needs to be set up accordingly.

## Gigachat Setup

To connect to Gigachat, you just need to provide GIGACHAT_CREDENTIALS at the start of the application.
This might take form of `.env` or other methods.


## Build

Your usual Docker build:

```sh
> docker build -t product-rag:0.1.0 .
```

## Run

To run, it is needed to provide GIGACHAT_CREDENTIALS (or other env vars according to docs).

```sh
> docker run --env-file .env -p 8000:8000 product-rag:0.1.0
```

## Usage

The image exposes one endpoint: POST /rag/

```
POST {query: str} -> str
```

FastAPI also leverages the OpenAPI spec of the app.
It might be viewed at {host}:8000/docs



# Container RAG
Простое приложение RAG (Retrieval-Augmented Generation), построенное на FastAPI и Chroma.

Приложение использует эмбеддинги от GigaChat и требует соответствующей настройки для работы.

# Настройка GigaChat
Для подключения к GigaChat необходимо задать переменную окружения GIGACHAT_CREDENTIALS при запуске приложения.

Это можно сделать, например, через файл .env:

```env
GIGACHAT_CREDENTIALS=ваш_токен_или_учётные_данные
```

Также переменную можно передать напрямую в окружении — как поддерживается Docker и другими системами.

# Сборка образа

Соберите Docker-образ стандартной командой:

```bash
docker build -t product-rag:0.1.0 .
```

# Запуск
Запустите контейнер, передав файл с переменными окружения (например, .env) и пробросив порт:

```bash
docker run --env-file .env -p 8000:8000 product-rag:0.1.0
```

Приложение станет доступно по адресу: http://localhost:8000

# Использование
Приложение предоставляет один эндпоинт:

POST /rag/
Тело запроса:

```json
{
  "query": "Ваш вопрос здесь"
}
```

Ответ:

```json
"Сгенерированный ответ на основе документов"
```

# Документация API
Полная интерактивная документация (Swagger UI) доступна по адресу:

- http://localhost:8000/docs
