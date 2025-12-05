# Dating API (Django REST Framework)

RESTful API для приложения знакомств с поддержкой CRUD операций, JWT-аутентификацией, пагинацией и Swagger документацией.

## ✨ Особенности

- ✅ **3 связанные таблицы**: `Profile`, `Match`, `Message`
- ✅ **JWT-аутентификация**: `djangorestframework-simplejwt`
- ✅ **Пагинация**: настроена для всех List endpoints (10 элементов на странице)
- ✅ **Swagger UI**: с кнопкой "Authorize" для JWT-токенов
- ✅ **Полный CRUD**: Create, Read, Update, Delete операции
- ✅ **Действия**: like, mutual matches, inbox, mark as read
- ✅ **Готово к интеграции**: с React/Vue/мобильными приложениями

## 📦 Структура проекта

```
lab6/
├── dating_api/              # Основной конфиг проекта
│   ├── settings.py         # Django настройки + DRF/JWT/Swagger
│   ├── urls.py             # Корневые URL маршруты
│   └── wsgi.py             # WSGI приложение
├── api/                    # Приложение API
│   ├── models.py           # Profile, Match, Message
│   ├── serializers.py      # DRF сериализаторы
│   ├── views.py            # ViewSets и эндпоинты
│   ├── urls.py             # API маршруты
│   ├── permissions.py      # Пользовательские разрешения
│   ├── signals.py          # Сигналы для создания Profile
│   ├── apps.py             # Конфиг приложения
│   └── admin.py            # Django Admin
├── manage.py               # Django CLI
├── requirements.txt        # Python зависимости
└── README.md              # Этот файл
```

## 🚀 Быстрый старт

### 1. Создайте виртуальное окружение (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Выполните миграции БД

```powershell
python manage.py migrate
python manage.py createsuperuser
```

### 3. Запустите сервер разработки

```powershell
python manage.py runserver
```

Сервер запустится на `http://127.0.0.1:8000/`

### 4. Откройте Swagger UI

Перейдите на `http://127.0.0.1:8000/swagger/`

## 🔐 Аутентификация JWT

### Получить токен

```bash
POST /api/token/
Content-Type: application/json

{
  "username": "user1",
  "password": "password123"
}
```

Ответ:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### В Swagger UI

1. Нажмите кнопку **"Authorize"** (вверху-справа)
2. Введите: `Bearer <access_token>`
3. Нажмите "Authorize"
4. Все дальнейшие запросы будут с этим токеном

### Обновить токен

```bash
POST /api/token/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

## 📚 API Эндпоинты

### Аутентификация и пользователь

| Метод | URL | Описание |
|-------|-----|---------|
| POST | `/api/register/` | Регистрация нового пользователя |
| GET | `/api/me/` | Получить текущего пользователя и профиль |
| POST | `/api/token/` | Получить JWT токен |
| POST | `/api/token/refresh/` | Обновить access токен |

### Профили

| Метод | URL | Описание |
|-------|-----|---------|
| GET | `/api/profiles/` | Список всех профилей (с пагинацией) |
| GET | `/api/profiles/{id}/` | Получить профиль по ID |
| GET | `/api/profiles/?username=john` | Поиск профилей по username |
| POST | `/api/profiles/{id}/like/` | Лайкнуть профиль (создать матч) |
| PUT | `/api/profiles/{id}/` | Обновить свой профиль |
| DELETE | `/api/profiles/{id}/` | Удалить свой профиль |

### Матчи

| Метод | URL | Описание |
|-------|-----|---------|
| GET | `/api/matches/` | Мои матчи (отправленные и полученные) |
| POST | `/api/matches/` | Создать новый матч |
| GET | `/api/matches/{id}/` | Получить матч по ID |
| GET | `/api/matches/mutual/` | Только взаимные матчи |
| DELETE | `/api/matches/{id}/` | Удалить матч |

### Сообщения

| Метод | URL | Описание |
|-------|-----|---------|
| GET | `/api/messages/` | Все сообщения (отправленные и полученные) |
| POST | `/api/messages/` | Отправить новое сообщение |
| GET | `/api/messages/{id}/` | Получить сообщение по ID |
| GET | `/api/messages/inbox/` | Входящие непрочитанные сообщения |
| POST | `/api/messages/{id}/mark_as_read/` | Отметить как прочитанное |
| PUT | `/api/messages/{id}/` | Обновить сообщение |
| DELETE | `/api/messages/{id}/` | Удалить сообщение |

## 💡 Примеры использования

### 1. Регистрация нового пользователя

```bash
POST http://127.0.0.1:8000/api/register/
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "SecurePass123!",
  "password2": "SecurePass123!",
  "first_name": "John",
  "last_name": "Doe"
}
```

Ответ:
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe"
}
```

### 2. Получить JWT токен

```bash
POST http://127.0.0.1:8000/api/token/
Content-Type: application/json

{
  "username": "john_doe",
  "password": "SecurePass123!"
}
```

### 3. Обновить свой профиль

```bash
PUT http://127.0.0.1:8000/api/profiles/1/
Content-Type: application/json
Authorization: Bearer <access_token>

{
  "bio": "Люблю путешествовать и читать",
  "gender": "male",
  "age": 28,
  "location": "Москва"
}
```

### 4. Получить текущий профиль

```bash
GET http://127.0.0.1:8000/api/me/
Authorization: Bearer <access_token>
```

Ответ:
```json
{
  "id": 1,
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe"
  },
  "username": "john_doe",
  "bio": "Люблю путешествовать и читать",
  "gender": "male",
  "age": 28,
  "location": "Москва",
  "created_at": "2025-12-05T10:30:00Z"
}
```

### 5. Поиск профилей

```bash
GET http://127.0.0.1:8000/api/profiles/?username=jane&page=1
Authorization: Bearer <access_token>
```

### 6. Лайкнуть профиль (создать матч)

```bash
POST http://127.0.0.1:8000/api/profiles/2/like/
Authorization: Bearer <access_token>
```

Ответ:
```json
{
  "detail": "Матч создан.",
  "is_mutual": false
}
```

Если обе стороны лайкнули друг друга:
```json
{
  "detail": "Взаимный матч!",
  "is_mutual": true
}
```

### 7. Получить взаимные матчи

```bash
GET http://127.0.0.1:8000/api/matches/mutual/
Authorization: Bearer <access_token>
```

### 8. Отправить сообщение

```bash
POST http://127.0.0.1:8000/api/messages/
Content-Type: application/json
Authorization: Bearer <access_token>

{
  "receiver": 2,
  "content": "Привет! Как дела?"
}
```

### 9. Получить входящие сообщения

```bash
GET http://127.0.0.1:8000/api/messages/inbox/
Authorization: Bearer <access_token>
```

### 10. Отметить сообщение как прочитанное

```bash
POST http://127.0.0.1:8000/api/messages/1/mark_as_read/
Authorization: Bearer <access_token>
```

## 🔍 Модели БД

### Profile (Профиль)
```python
- id: BigAutoField (Primary Key)
- user: OneToOneField(User)  # Связь 1:1 с Django User
- bio: TextField
- gender: CharField
- age: PositiveIntegerField
- location: CharField
- created_at: DateTimeField
```

### Match (Матч)
```python
- id: BigAutoField (Primary Key)
- from_profile: ForeignKey(Profile)  # Кто отправил матч
- to_profile: ForeignKey(Profile)    # Кому отправили матч
- is_mutual: BooleanField            # Взаимный ли матч
- created_at: DateTimeField
- unique_together: (from_profile, to_profile)
```

### Message (Сообщение)
```python
- id: BigAutoField (Primary Key)
- sender: ForeignKey(Profile)        # Отправитель
- receiver: ForeignKey(Profile)      # Получатель
- content: TextField
- sent_at: DateTimeField
- read: BooleanField
```

## ⚙️ Настройки (settings.py)

### REST Framework
```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}
```

### Swagger Security
```python
SWAGGER_SETTINGS = {
    'SECURITY_DEFINITIONS': {
        'Bearer': {
            'type': 'apiKey',
            'name': 'Authorization',
            'in': 'header'
        }
    },
}
```

## 🧪 Тестирование в Swagger

1. Откройте `http://127.0.0.1:8000/swagger/`
2. Разверните POST `/api/register/`
3. Нажмите "Try it out"
4. Заполните форму с данными пользователя
5. Нажмите "Execute"
6. Скопируйте `username` из ответа
7. В POST `/api/token/` введите username и password
8. Копируйте `access` токен
9. Нажмите "Authorize" вверху
10. Введите: `Bearer <access_token>`
11. Теперь тестируйте остальные endpoint'ы

## 📱 Интеграция с фронтендом

### React пример

```javascript
// Регистрация
const register = async (data) => {
  const response = await fetch('http://127.0.0.1:8000/api/register/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  return response.json();
};

// Получить токен
const login = async (username, password) => {
  const response = await fetch('http://127.0.0.1:8000/api/token/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, password }),
  });
  const data = await response.json();
  localStorage.setItem('access', data.access);
  localStorage.setItem('refresh', data.refresh);
  return data;
};

// Защищённый запрос
const fetchProtected = async (url) => {
  const token = localStorage.getItem('access');
  const response = await fetch(url, {
    headers: { 'Authorization': `Bearer ${token}` },
  });
  return response.json();
};

// Использование
const profiles = await fetchProtected('http://127.0.0.1:8000/api/profiles/');
```

### Vue.js пример

```javascript
// API Service
const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api',
});

// Добавить токен к каждому запросу
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Использование в компоненте
export default {
  data() {
    return { profiles: [] };
  },
  async created() {
    const response = await api.get('/profiles/');
    this.profiles = response.data.results;
  },
};
```

## 🐛 Способы отладки

1. **Django Admin**: http://127.0.0.1:8000/admin/ (войдите с суперпользователем)
2. **Swagger**: http://127.0.0.1:8000/swagger/ (полная интерактивная документация)
3. **ReDoc**: http://127.0.0.1:8000/redoc/ (альтернативная документация)

## 📝 Логирование

Включите отладку в `settings.py`:
```python
DEBUG = True
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}
```

## 🚀 Развёртывание

Для production:
1. Установите `gunicorn`: `pip install gunicorn`
2. Соберите static файлы: `python manage.py collectstatic`
3. Запустите с gunicorn: `gunicorn dating_api.wsgi:application`
4. Используйте Nginx как reverse proxy
5. Настройте CORS для вашего фронтенда в `settings.py`

## 📦 Зависимости

- Django >= 4.0
- djangorestframework >= 3.13
- djangorestframework-simplejwt >= 5.2
- drf-yasg >= 1.20

## 📄 Лицензия

MIT
