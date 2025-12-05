#!/bin/bash
# Dating API - примеры использования curl

BASE_URL="http://127.0.0.1:8000/api"

# 1. Регистрация пользователя 1
echo "1. Регистрация пользователя john_doe..."
curl -X POST "$BASE_URL/register/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePass123!",
    "password2": "SecurePass123!",
    "first_name": "John",
    "last_name": "Doe"
  }'
echo -e "\n\n"

# 2. Регистрация пользователя 2
echo "2. Регистрация пользователя jane_smith..."
curl -X POST "$BASE_URL/register/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "jane_smith",
    "email": "jane@example.com",
    "password": "SecurePass456!",
    "password2": "SecurePass456!",
    "first_name": "Jane",
    "last_name": "Smith"
  }'
echo -e "\n\n"

# 3. Получить токен для john_doe
echo "3. Получить JWT токен для john_doe..."
TOKEN_JOHN=$(curl -s -X POST "$BASE_URL/token/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "SecurePass123!"
  }' | grep -o '"access":"[^"]*' | cut -d'"' -f4)
echo "Token John: $TOKEN_JOHN"
echo -e "\n\n"

# 4. Получить токен для jane_smith
echo "4. Получить JWT токен для jane_smith..."
TOKEN_JANE=$(curl -s -X POST "$BASE_URL/token/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "jane_smith",
    "password": "SecurePass456!"
  }' | grep -o '"access":"[^"]*' | cut -d'"' -f4)
echo "Token Jane: $TOKEN_JANE"
echo -e "\n\n"

# 5. Получить текущего пользователя (john)
echo "5. Получить текущего пользователя (john)..."
curl -X GET "$BASE_URL/me/" \
  -H "Authorization: Bearer $TOKEN_JOHN"
echo -e "\n\n"

# 6. Обновить профиль john
echo "6. Обновить профиль john_doe..."
curl -X PUT "$BASE_URL/profiles/1/" \
  -H "Authorization: Bearer $TOKEN_JOHN" \
  -H "Content-Type: application/json" \
  -d '{
    "bio": "Люблю путешествовать и читать",
    "gender": "male",
    "age": 28,
    "location": "Москва"
  }'
echo -e "\n\n"

# 7. Обновить профиль jane
echo "7. Обновить профиль jane_smith..."
curl -X PUT "$BASE_URL/profiles/2/" \
  -H "Authorization: Bearer $TOKEN_JANE" \
  -H "Content-Type: application/json" \
  -d '{
    "bio": "Люблю кино и готовить",
    "gender": "female",
    "age": 26,
    "location": "Санкт-Петербург"
  }'
echo -e "\n\n"

# 8. Получить список всех профилей
echo "8. Получить список всех профилей..."
curl -X GET "$BASE_URL/profiles/?page=1" \
  -H "Authorization: Bearer $TOKEN_JOHN"
echo -e "\n\n"

# 9. Лайкнуть профиль jane (создать матч)
echo "9. John лайкнет Jane..."
curl -X POST "$BASE_URL/profiles/2/like/" \
  -H "Authorization: Bearer $TOKEN_JOHN"
echo -e "\n\n"

# 10. Jane лайкнет John (создать взаимный матч)
echo "10. Jane лайкнет John (создать взаимный матч)..."
curl -X POST "$BASE_URL/profiles/1/like/" \
  -H "Authorization: Bearer $TOKEN_JANE"
echo -e "\n\n"

# 11. Получить мои матчи
echo "11. Получить мои матчи (john)..."
curl -X GET "$BASE_URL/matches/?page=1" \
  -H "Authorization: Bearer $TOKEN_JOHN"
echo -e "\n\n"

# 12. Получить только взаимные матчи
echo "12. Получить только взаимные матчи..."
curl -X GET "$BASE_URL/matches/mutual/?page=1" \
  -H "Authorization: Bearer $TOKEN_JOHN"
echo -e "\n\n"

# 13. John отправит сообщение Jane
echo "13. John отправит сообщение Jane..."
curl -X POST "$BASE_URL/messages/" \
  -H "Authorization: Bearer $TOKEN_JOHN" \
  -H "Content-Type: application/json" \
  -d '{
    "receiver": 2,
    "content": "Привет Jane! Как дела? Мне очень нравится твой профиль!"
  }'
echo -e "\n\n"

# 14. Jane отправит сообщение John
echo "14. Jane отправит сообщение John..."
curl -X POST "$BASE_URL/messages/" \
  -H "Authorization: Bearer $TOKEN_JANE" \
  -H "Content-Type: application/json" \
  -d '{
    "receiver": 1,
    "content": "Привет John! Спасибо, ты тоже очень интересный человек!"
  }'
echo -e "\n\n"

# 15. Получить входящие сообщения
echo "15. Получить входящие непрочитанные сообщения (jane)..."
curl -X GET "$BASE_URL/messages/inbox/?page=1" \
  -H "Authorization: Bearer $TOKEN_JANE"
echo -e "\n\n"

# 16. Получить все сообщения
echo "16. Получить все сообщения (john)..."
curl -X GET "$BASE_URL/messages/?page=1" \
  -H "Authorization: Bearer $TOKEN_JOHN"
echo -e "\n\n"

# 17. Отметить сообщение как прочитанное
echo "17. Отметить сообщение как прочитанное..."
curl -X POST "$BASE_URL/messages/1/mark_as_read/" \
  -H "Authorization: Bearer $TOKEN_JANE"
echo -e "\n\n"

# 18. Поиск профилей по username
echo "18. Поиск профилей по username..."
curl -X GET "$BASE_URL/profiles/?username=john&page=1" \
  -H "Authorization: Bearer $TOKEN_JANE"
echo -e "\n\n"

# 19. Обновить токен (refresh)
echo "19. Обновить access токен..."
REFRESH_TOKEN=$(curl -s -X POST "$BASE_URL/token/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "SecurePass123!"
  }' | grep -o '"refresh":"[^"]*' | cut -d'"' -f4)
curl -X POST "$BASE_URL/token/refresh/" \
  -H "Content-Type: application/json" \
  -d "{\"refresh\": \"$REFRESH_TOKEN\"}"
echo -e "\n\n"

echo "Примеры использования завершены!"
