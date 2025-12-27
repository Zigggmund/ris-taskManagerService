# Task Service API

REST-сервис для управления задачами.

## Базовый URL
http://localhost:8001/api/v1

## Эндпоинты

### Создание задачи
POST /tasks

Request:
```json
{
  "name": "Полить цветы"
}
```

Response 201:
```json
{
  "id": 1,
  "name": "Полить цветы",
  "completed": false
}
```
---

### Получение задачи по ID
GET /tasks/{id}

Response 200:
```json
{
  "id": 1,
  "name": "Полить цветы",
  "completed": false
}
```
Response 404:
```json
{
  "errorCode": "TASK_NOT_FOUND",
  "message": "Task with id 1 was not found",
  "timestamp": "..."
}
```
---

### Обновление задачи
PUT /tasks/{id}

Request:
```json
{
  "name": "Сделать отчет",
  "completed": true
}
```
Response 200:
```json
{
  "id": 1,
  "name": "Сделать отчет",
  "completed": true
}
```
Response 404:
```json
{
  "errorCode": "TASK_NOT_FOUND",
  "message": "Task with id 1 was not found",
  "timestamp": "..."
}
```

---

### Получение всех задач
GET /tasks

Response 200:
```json
[
  {
    "id": 1,
    "name": "Сделать отчет",
    "completed": false
  }
]
```
## Запуск
1) Запуск сервера (8001 порт):
uvicorn server_:app --reload
2) Запуск клиента
python client.py
3) Возможен также запуск сервера через docker
docker build -t task-service .
docker run -p 8001:8001 task-service

## Примеры вызова API

### Python (requests)

```python
import requests

requests.post(
    "http://localhost:8001/api/v1/tasks",
    json={"name": "New task"}
)
