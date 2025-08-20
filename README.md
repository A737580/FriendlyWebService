# FriendlyWebService
FriendlyWebService - это эхо веб-сервис.

## Стек технологий
```txt
- Python 3.13
- Django
- Docker / Docker Compose
```
## Запуск проекта

### 1. Клонируем репозиторий

```bash
git clone https://github.com/A737580/FriendlyWebService.git
cd FriendlyWebService

```

### 2. Запускаем через Docker Compose

```bash
docker-compose up -d
```


## 📡 Эндпоинты API

```http
GET /api
    Query параметры:
      - name: str — имя, кого будет приветствовать эхо-сервис
      - message: str — сообщение которое будет продублировано
    Ответ:
      text/html : [ 
        Hello {name,default=Аноним}! {message,default=Давай дружить}! 
        ]
```