# 🎉 Dating API - Полная реализация всех требований

## ✅ Выполненные требования

### 1. ✅ БД с 3+ связанными таблицами
- **Profile** (Профиль) — OneToOneField на User
- **Match** (Матч) — ForeignKey на Profile (from_profile, to_profile)
- **Message** (Сообщение) — ForeignKey на Profile (sender, receiver)

### 2. ✅ JWT-аутентификация
- Используется `djangorestframework-simplejwt`
- Эндпоинты:
  - POST `/api/register/` — регистрация с проверкой паролей
  - POST `/api/token/` — получить access и refresh токены
  - POST `/api/token/refresh/` — обновить access токен
  - GET `/api/me/` — получить текущего пользователя

### 3. ✅ Пагинация на всех List endpoints
- Настройка: `PAGE_SIZE = 10`
- Работает на: `/api/profiles/`, `/api/matches/`, `/api/messages/`
- Поддержка `?page=1`, `?page=2` и т.д.

### 4. ✅ Swagger документация
- Доступна по `http://127.0.0.1:8000/swagger/`
- ReDoc альтернатива: `http://127.0.0.1:8000/redoc/`
- Интерактивная документация всех эндпоинтов

### 5. ✅ Кнопка "Authorize" в Swagger
- Нажмите "Authorize" (вверху-справа)
- Введите: `Bearer <access_token>`
- Все запросы будут с этим токеном

## 📊 Статистика реализации

- **Моделей**: 3 (Profile, Match, Message)
- **Сериализаторов**: 5 (User, UserRegister, Profile, Match, Message)
- **ViewSets**: 3 (ProfileViewSet, MatchViewSet, MessageViewSet)
- **API эндпоинтов**: 20+
- **Тестов**: 25 (все пройдены ✅)
- **CRUD операций**: Полная поддержка (Create, Read, Update, Delete)

## 🚀 Запуск API

```powershell
# 1. Создать виртуальное окружение
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Установить зависимости
pip install -r requirements.txt

# 3. Выполнить миграции
python manage.py migrate

# 4. Создать суперпользователя (если нужно)
python manage.py createsuperuser

# 5. Запустить сервер
python manage.py runserver
```

Сервер будет доступен на `http://127.0.0.1:8000/`

## 🧪 Запуск тестов

```powershell
# Запустить все тесты
python manage.py test api.tests

# С подробным выводом
python manage.py test api.tests -v 2

# Запустить конкретный тест
python manage.py test api.tests.AuthenticationTestCase.test_get_token
```

**Результат**: 25/25 тестов пройдено ✅

## 📋 Полный список API эндпоинтов

### Аутентификация (не требует токена, кроме `/me/`)
- `POST /api/register/` — регистрация
- `GET /api/me/` — текущий пользователь ⚠️ требует токен
- `POST /api/token/` — получить токен
- `POST /api/token/refresh/` — обновить токен

### Профили (все требуют токен)
- `GET /api/profiles/` — список профилей (с пагинацией)
- `GET /api/profiles/{id}/` — профиль по ID
- `GET /api/profiles/?username=john` — поиск по username
- `POST /api/profiles/{id}/like/` — лайкнуть профиль (создать матч)
- `PUT /api/profiles/{id}/` — обновить профиль (только свой)
- `DELETE /api/profiles/{id}/` — удалить профиль (только свой)

### Матчи (все требуют токен)
- `GET /api/matches/` — мои матчи (с пагинацией)
- `POST /api/matches/` — создать матч
- `GET /api/matches/{id}/` — матч по ID
- `GET /api/matches/mutual/` — только взаимные матчи
- `DELETE /api/matches/{id}/` — удалить матч

### Сообщения (все требуют токен)
- `GET /api/messages/` — все сообщения (с пагинацией)
- `POST /api/messages/` — отправить сообщение
- `GET /api/messages/{id}/` — сообщение по ID
- `GET /api/messages/inbox/` — входящие непрочитанные
- `POST /api/messages/{id}/mark_as_read/` — отметить как прочитанное
- `PUT /api/messages/{id}/` — обновить сообщение
- `DELETE /api/messages/{id}/` — удалить сообщение

## 💡 Примеры использования

### 1. Регистрация в Swagger
1. Откройте `http://127.0.0.1:8000/swagger/`
2. Разверните `POST /api/register/`
3. Нажмите "Try it out"
4. Заполните форму:
   ```json
   {
     "username": "john_doe",
     "email": "john@example.com",
     "password": "SecurePass123!",
     "password2": "SecurePass123!",
     "first_name": "John",
     "last_name": "Doe"
   }
   ```
5. Нажмите "Execute"

### 2. Получить JWT токен
1. В Swagger найдите `POST /api/token/`
2. "Try it out"
3. Заполните:
   ```json
   {
     "username": "john_doe",
     "password": "SecurePass123!"
   }
   ```
4. Скопируйте значение `access` поля

### 3. Авторизация в Swagger
1. Нажмите кнопку "Authorize" (вверху-справа)
2. Введите: `Bearer <скопированный_access_токен>`
3. Нажмите "Authorize"
4. Закройте диалог

### 4. Тестирование эндпоинтов
Теперь все POST, PUT, DELETE запросы будут автоматически включать токен:

1. Обновить профиль: PUT `/api/profiles/1/`
2. Получить текущего пользователя: GET `/api/me/`
3. Лайкнуть профиль: POST `/api/profiles/2/like/`
4. И так далее...

## 📱 Интеграция с фронтендом

### React пример (axios)
```javascript
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api'
});

// Регистрация
const register = async (userData) => {
  try {
    const response = await api.post('/register/', userData);
    return response.data;
  } catch (error) {
    console.error('Registration error:', error.response.data);
  }
};

// Вход
const login = async (username, password) => {
  try {
    const response = await api.post('/token/', { username, password });
    const { access } = response.data;
    localStorage.setItem('token', access);
    api.defaults.headers.common['Authorization'] = `Bearer ${access}`;
    return access;
  } catch (error) {
    console.error('Login error:', error.response.data);
  }
};

// Получить профили
const getProfiles = async (page = 1) => {
  try {
    const response = await api.get(`/profiles/?page=${page}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching profiles:', error);
  }
};

// Лайкнуть профиль
const likeProfile = async (profileId) => {
  try {
    const response = await api.post(`/profiles/${profileId}/like/`);
    return response.data;
  } catch (error) {
    console.error('Like error:', error.response.data);
  }
};
```

### Vue.js пример
```javascript
// api.js
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api'
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default api;
```

```vue
<!-- ProfileList.vue -->
<template>
  <div>
    <h1>Профили</h1>
    <div v-for="profile in profiles" :key="profile.id" class="profile-card">
      <h3>{{ profile.user.first_name }} {{ profile.user.last_name }}</h3>
      <p>{{ profile.bio }}</p>
      <p>Возраст: {{ profile.age }}, Город: {{ profile.location }}</p>
      <button @click="likeProfile(profile.id)">❤️ Лайкнуть</button>
    </div>
    <div v-if="nextPage">
      <button @click="loadMore">Ещё профили</button>
    </div>
  </div>
</template>

<script>
import api from '@/api';

export default {
  data() {
    return {
      profiles: [],
      nextPage: null,
      currentPage: 1
    };
  },
  async mounted() {
    await this.loadProfiles();
  },
  methods: {
    async loadProfiles() {
      try {
        const response = await api.get(`/profiles/?page=${this.currentPage}`);
        this.profiles = response.data.results;
        this.nextPage = response.data.next;
      } catch (error) {
        console.error('Error:', error);
      }
    },
    async likeProfile(profileId) {
      try {
        const response = await api.post(`/profiles/${profileId}/like/`);
        alert(response.data.detail);
      } catch (error) {
        console.error('Error:', error);
      }
    },
    async loadMore() {
      this.currentPage++;
      await this.loadProfiles();
    }
  }
};
</script>
```

## 🔧 Структура проекта

```
lab6/
├── dating_api/
│   ├── __init__.py
│   ├── settings.py         # DRF, JWT, Swagger, Pagination
│   ├── urls.py             # Swagger, API, Redirect root
│   └── wsgi.py
├── api/
│   ├── __init__.py
│   ├── models.py           # Profile, Match, Message
│   ├── serializers.py      # 5 сериализаторов
│   ├── views.py            # ViewSets + actions
│   ├── urls.py             # API маршруты
│   ├── permissions.py      # IsOwnerOrReadOnly
│   ├── signals.py          # Auto-create Profile
│   ├── apps.py             # Инициализация сигналов
│   ├── admin.py            # Admin регистрация
│   ├── tests.py            # 25 тестов (все пройдены)
│   └── migrations/
│       └── 0001_initial.py
├── manage.py
├── requirements.txt
├── README.md               # Подробная документация
├── examples.sh             # curl примеры
├── examples.ps1            # PowerShell примеры
└── TESTING.md              # Этот файл
```

## 🔐 Безопасность

- ✅ JWT аутентификация (SimpleJWT)
- ✅ Разрешения: IsAuthenticated на защищённых эндпоинтах
- ✅ Разрешения: IsOwnerOrReadOnly на обновление профилей
- ✅ CORS может быть настроен через django-cors-headers
- ✅ Хэширование паролей Django встроено

## 📚 Дополнительная информация

### Настройка CORS для фронтенда
```python
# settings.py
INSTALLED_APPS = [
    ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    ...
]

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",  # React dev server
    "http://localhost:8080",  # Vue dev server
]
```

### Production развёртывание
```bash
pip install gunicorn
python manage.py collectstatic --noinput
gunicorn dating_api.wsgi:application --bind 0.0.0.0:8000
```

## 📞 Поддержка

Для отладки используйте:
- Django Admin: `http://127.0.0.1:8000/admin/`
- Swagger: `http://127.0.0.1:8000/swagger/`
- Logs: `python manage.py runserver` с DEBUG=True

---

**Статус**: ✅ Полная реализация всех требований
**Тесты**: ✅ 25/25 пройдены
**Готовность**: ✅ К интеграции с React/Vue/мобильными приложениями
