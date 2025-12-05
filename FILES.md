# 📁 Структура файлов проекта Dating API

## Основные файлы проекта

### Django Project (dating_api/)
```
dating_api/
├── __init__.py              # Пустой файл инициализации пакета
├── settings.py              # Конфигурация Django проекта
│   - INSTALLED_APPS включает: rest_framework, drf_yasg, api
│   - REST_FRAMEWORK: JWT аутентификация, пагинация (PAGE_SIZE=10)
│   - SWAGGER_SETTINGS для кнопки Authorize
├── urls.py                  # Корневые URL маршруты
│   - Redirect с / на /swagger/
│   - Включает api.urls
│   - Swagger и ReDoc документация
└── wsgi.py                  # WSGI приложение для production
```

### Django App (api/)
```
api/
├── __init__.py              # Инициализация приложения
├── apps.py                  # Конфигурация приложения (ApiConfig)
│   - Вызывает import api.signals в методе ready()
├── models.py                # 3 модели БД
│   - Profile (user, bio, gender, age, location, created_at)
│   - Match (from_profile, to_profile, is_mutual, created_at)
│   - Message (sender, receiver, content, sent_at, read)
├── serializers.py           # 5 сериализаторов DRF
│   - UserSerializer (id, username, email, first_name, last_name)
│   - UserRegisterSerializer (с проверкой паролей)
│   - ProfileSerializer (с read-only fields)
│   - MatchSerializer (с дополнительными полями)
│   - MessageSerializer (с дополнительными полями)
├── views.py                 # ViewSets и API views
│   - register (APIView) - регистрация нового пользователя
│   - current_user (APIView) - получить текущего пользователя
│   - ProfileViewSet - CRUD профилей + like action
│   - MatchViewSet - CRUD матчей + mutual action
│   - MessageViewSet - CRUD сообщений + inbox и mark_as_read actions
├── urls.py                  # API маршруты
│   - DefaultRouter для ViewSets
│   - register и me endpoints
│   - token и token/refresh endpoints
├── permissions.py           # Пользовательские разрешения
│   - IsOwnerOrReadOnly - разрешить редактировать только владельцу
├── signals.py               # Сигналы Django
│   - Автоматически создают Profile при создании User
├── admin.py                 # Django Admin регистрация
│   - ProfileAdmin с list_display
│   - MatchAdmin с list_display
│   - MessageAdmin с list_display
├── tests.py                 # 25 unit тестов
│   - UserRegistrationTestCase (3 теста)
│   - ProfileTestCase (7 тестов)
│   - MatchTestCase (2 теста)
│   - MessageTestCase (4 теста)
│   - PaginationTestCase (3 теста)
│   - AuthenticationTestCase (5 тестов)
└── migrations/
    └── 0001_initial.py      # Начальные миграции (автогенерированные)
```

### Конфигурационные файлы
```
manage.py                   # Django CLI для управления проектом
requirements.txt            # Python зависимости
                           - Django>=4.0
                           - djangorestframework>=3.13
                           - djangorestframework-simplejwt>=5.2
                           - drf-yasg>=1.20
```

### Документация
```
README.md                   # Полная документация API на русском
                           - Структура проекта
                           - Быстрый старт
                           - Все API эндпоинты
                           - Примеры использования
                           - Интеграция с React/Vue
                           - Развёртывание

TESTING.md                  # Тестирование и примеры
                           - Выполненные требования
                           - Запуск тестов
                           - Примеры curl/PowerShell
                           - Примеры React/Vue
                           - Безопасность

FILES.md                    # Этот файл
                           - Структура проекта
                           - Описание каждого файла
```

### Примеры использования
```
examples.sh                 # Примеры curl-команд для Linux/macOS
                           - Регистрация пользователей
                           - Получение токенов
                           - CRUD операции
                           - Лайки и матчи
                           - Сообщения

examples.ps1                # Примеры PowerShell для Windows
                           - Все то же, но в PowerShell синтаксисе
                           - Использует Invoke-RestMethod
                           - Цветной вывод
```

## 📊 Зависимости и версии

| Пакет | Версия | Назначение |
|-------|--------|-----------|
| Django | >=4.0 | Веб-фреймворк |
| djangorestframework | >=3.13 | REST API фреймворк |
| djangorestframework-simplejwt | >=5.2 | JWT аутентификация |
| drf-yasg | >=1.20 | Swagger/OpenAPI документация |

## 🔗 Связи между файлами

```
manage.py
├── dating_api/settings.py
│   ├── api (INSTALLED_APPS)
│   └── REST_FRAMEWORK (пагинация, аутентификация)
├── dating_api/urls.py
│   ├── api/urls.py
│   │   ├── api/views.py
│   │   │   ├── api/serializers.py
│   │   │   │   └── api/models.py
│   │   │   └── api/permissions.py
│   │   └── rest_framework_simplejwt (токены)
│   └── drf_yasg (Swagger)
└── api/apps.py
    └── api/signals.py
        ├── api/models.py
        └── django.contrib.auth (User model)
```

## 🧪 Файлы для тестирования

```
api/tests.py
├── UserRegistrationTestCase
│   ├── test_register_user_success
│   ├── test_register_user_password_mismatch
│   └── test_register_duplicate_username
├── ProfileTestCase
│   ├── test_list_profiles
│   ├── test_get_profile_detail
│   ├── test_update_own_profile
│   ├── test_cannot_update_other_profile
│   ├── test_search_profiles_by_username
│   ├── test_like_profile
│   ├── test_mutual_like
│   └── test_cannot_like_own_profile
├── MatchTestCase
│   ├── test_list_matches
│   └── test_get_mutual_matches
├── MessageTestCase
│   ├── test_send_message
│   ├── test_get_messages
│   ├── test_get_inbox
│   └── test_mark_message_as_read
├── PaginationTestCase
│   ├── test_pagination_default_page_size
│   ├── test_pagination_second_page
│   └── test_messages_pagination
└── AuthenticationTestCase
    ├── test_get_token
    ├── test_invalid_credentials
    ├── test_access_protected_endpoint_without_token
    ├── test_access_protected_endpoint_with_token
    └── test_refresh_token
```

## 📝 Миграции БД

```
api/migrations/
└── 0001_initial.py
    ├── Create model Profile
    │   - Поля: id, user, bio, gender, age, location, created_at
    │   - Связи: OneToOneField(User)
    ├── Create model Match
    │   - Поля: id, from_profile, to_profile, is_mutual, created_at
    │   - Связи: ForeignKey(Profile) x2
    │   - Ограничения: unique_together
    └── Create model Message
        - Поля: id, sender, receiver, content, sent_at, read
        - Связи: ForeignKey(Profile) x2
```

## 🚀 Порядок выполнения при запуске

1. **manage.py** вызывает settings.py
2. **settings.py** загружает приложения из INSTALLED_APPS
3. **api/apps.py** (ApiConfig) вызывает ready()
4. **api/signals.py** регистрирует сигналы для автосоздания Profile
5. **dating_api/urls.py** инициализирует маршруты
6. **api/urls.py** регистрирует ViewSets в DefaultRouter
7. **drf_yasg** создаёт Swagger схему на основе моделей и сериализаторов

## 🔄 Основной цикл запроса

1. Клиент отправляет HTTP запрос на URL
2. **dating_api/urls.py** определяет эндпоинт
3. **api/urls.py** маршрутизирует на ViewSet
4. **api/views.py** обрабатывает запрос
5. **api/permissions.py** проверяет разрешения
6. **api/serializers.py** сериализует/десериализует данные
7. **api/models.py** сохраняет/получает данные из БД
8. Ответ отправляется клиенту в JSON

## 📦 Стандартные файлы Django

- **manage.py** - управление проектом
- **db.sqlite3** - база данных SQLite (создаётся при `migrate`)
- **.venv/** - виртуальное окружение Python (если создано)

## 🎯 Файлы по функциям

### Аутентификация
- api/views.py - `register`, `current_user` views
- api/serializers.py - `UserRegisterSerializer`
- rest_framework_simplejwt (внешняя)

### Профили
- api/models.py - `Profile` model
- api/serializers.py - `ProfileSerializer`
- api/views.py - `ProfileViewSet` с `like` action
- api/permissions.py - `IsOwnerOrReadOnly`

### Матчи
- api/models.py - `Match` model
- api/serializers.py - `MatchSerializer`
- api/views.py - `MatchViewSet` с `mutual` action

### Сообщения
- api/models.py - `Message` model
- api/serializers.py - `MessageSerializer`
- api/views.py - `MessageViewSet` с `inbox` и `mark_as_read` actions

### Документация
- drf_yasg (внешняя) - Swagger/OpenAPI
- dating_api/urls.py - инициализация drf_yasg

### Тестирование
- api/tests.py - 25 unit тестов

### Примеры
- examples.sh - curl примеры (Unix)
- examples.ps1 - PowerShell примеры (Windows)
- README.md - примеры Python/JavaScript/Vue
- TESTING.md - примеры использования

---

**Всего файлов Python**: 12
**Всего строк кода**: ~1500
**Тестовое покрытие**: 25 тестов ✅
