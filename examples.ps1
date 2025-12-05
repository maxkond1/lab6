# Dating API - примеры использования PowerShell

$BASE_URL = "http://127.0.0.1:8000/api"

# 1. Регистрация пользователя 1
Write-Host "1. Регистрация пользователя john_doe..." -ForegroundColor Cyan
$body1 = @{
    username = "john_doe"
    email = "john@example.com"
    password = "SecurePass123!"
    password2 = "SecurePass123!"
    first_name = "John"
    last_name = "Doe"
} | ConvertTo-Json

Invoke-RestMethod -Uri "$BASE_URL/register/" `
    -Method Post `
    -Headers @{"Content-Type" = "application/json"} `
    -Body $body1 | ConvertTo-Json | Write-Host
Write-Host "`n"

# 2. Регистрация пользователя 2
Write-Host "2. Регистрация пользователя jane_smith..." -ForegroundColor Cyan
$body2 = @{
    username = "jane_smith"
    email = "jane@example.com"
    password = "SecurePass456!"
    password2 = "SecurePass456!"
    first_name = "Jane"
    last_name = "Smith"
} | ConvertTo-Json

Invoke-RestMethod -Uri "$BASE_URL/register/" `
    -Method Post `
    -Headers @{"Content-Type" = "application/json"} `
    -Body $body2 | ConvertTo-Json | Write-Host
Write-Host "`n"

# 3. Получить токен для john_doe
Write-Host "3. Получить JWT токен для john_doe..." -ForegroundColor Cyan
$tokenBody1 = @{
    username = "john_doe"
    password = "SecurePass123!"
} | ConvertTo-Json

$tokenResponse1 = Invoke-RestMethod -Uri "$BASE_URL/token/" `
    -Method Post `
    -Headers @{"Content-Type" = "application/json"} `
    -Body $tokenBody1

$TOKEN_JOHN = $tokenResponse1.access
Write-Host "Token John: $TOKEN_JOHN" -ForegroundColor Green
Write-Host "`n"

# 4. Получить токен для jane_smith
Write-Host "4. Получить JWT токен для jane_smith..." -ForegroundColor Cyan
$tokenBody2 = @{
    username = "jane_smith"
    password = "SecurePass456!"
} | ConvertTo-Json

$tokenResponse2 = Invoke-RestMethod -Uri "$BASE_URL/token/" `
    -Method Post `
    -Headers @{"Content-Type" = "application/json"} `
    -Body $tokenBody2

$TOKEN_JANE = $tokenResponse2.access
Write-Host "Token Jane: $TOKEN_JANE" -ForegroundColor Green
Write-Host "`n"

# 5. Получить текущего пользователя (john)
Write-Host "5. Получить текущего пользователя (john)..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/me/" `
    -Method Get `
    -Headers @{"Authorization" = "Bearer $TOKEN_JOHN"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 6. Обновить профиль john
Write-Host "6. Обновить профиль john_doe..." -ForegroundColor Cyan
$profileBody1 = @{
    bio = "Люблю путешествовать и читать"
    gender = "male"
    age = 28
    location = "Москва"
} | ConvertTo-Json

Invoke-RestMethod -Uri "$BASE_URL/profiles/1/" `
    -Method Put `
    -Headers @{
        "Authorization" = "Bearer $TOKEN_JOHN"
        "Content-Type" = "application/json"
    } `
    -Body $profileBody1 | ConvertTo-Json | Write-Host
Write-Host "`n"

# 7. Обновить профиль jane
Write-Host "7. Обновить профиль jane_smith..." -ForegroundColor Cyan
$profileBody2 = @{
    bio = "Люблю кино и готовить"
    gender = "female"
    age = 26
    location = "Санкт-Петербург"
} | ConvertTo-Json

Invoke-RestMethod -Uri "$BASE_URL/profiles/2/" `
    -Method Put `
    -Headers @{
        "Authorization" = "Bearer $TOKEN_JANE"
        "Content-Type" = "application/json"
    } `
    -Body $profileBody2 | ConvertTo-Json | Write-Host
Write-Host "`n"

# 8. Получить список всех профилей
Write-Host "8. Получить список всех профилей..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/profiles/?page=1" `
    -Method Get `
    -Headers @{"Authorization" = "Bearer $TOKEN_JOHN"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 9. Лайкнуть профиль jane (создать матч)
Write-Host "9. John лайкнет Jane..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/profiles/2/like/" `
    -Method Post `
    -Headers @{"Authorization" = "Bearer $TOKEN_JOHN"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 10. Jane лайкнет John (создать взаимный матч)
Write-Host "10. Jane лайкнет John (создать взаимный матч)..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/profiles/1/like/" `
    -Method Post `
    -Headers @{"Authorization" = "Bearer $TOKEN_JANE"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 11. Получить мои матчи
Write-Host "11. Получить мои матчи (john)..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/matches/?page=1" `
    -Method Get `
    -Headers @{"Authorization" = "Bearer $TOKEN_JOHN"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 12. Получить только взаимные матчи
Write-Host "12. Получить только взаимные матчи..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/matches/mutual/?page=1" `
    -Method Get `
    -Headers @{"Authorization" = "Bearer $TOKEN_JOHN"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 13. John отправит сообщение Jane
Write-Host "13. John отправит сообщение Jane..." -ForegroundColor Cyan
$messageBody1 = @{
    receiver = 2
    content = "Привет Jane! Как дела? Мне очень нравится твой профиль!"
} | ConvertTo-Json

Invoke-RestMethod -Uri "$BASE_URL/messages/" `
    -Method Post `
    -Headers @{
        "Authorization" = "Bearer $TOKEN_JOHN"
        "Content-Type" = "application/json"
    } `
    -Body $messageBody1 | ConvertTo-Json | Write-Host
Write-Host "`n"

# 14. Jane отправит сообщение John
Write-Host "14. Jane отправит сообщение John..." -ForegroundColor Cyan
$messageBody2 = @{
    receiver = 1
    content = "Привет John! Спасибо, ты тоже очень интересный человек!"
} | ConvertTo-Json

Invoke-RestMethod -Uri "$BASE_URL/messages/" `
    -Method Post `
    -Headers @{
        "Authorization" = "Bearer $TOKEN_JANE"
        "Content-Type" = "application/json"
    } `
    -Body $messageBody2 | ConvertTo-Json | Write-Host
Write-Host "`n"

# 15. Получить входящие сообщения
Write-Host "15. Получить входящие непрочитанные сообщения (jane)..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/messages/inbox/?page=1" `
    -Method Get `
    -Headers @{"Authorization" = "Bearer $TOKEN_JANE"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 16. Получить все сообщения
Write-Host "16. Получить все сообщения (john)..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/messages/?page=1" `
    -Method Get `
    -Headers @{"Authorization" = "Bearer $TOKEN_JOHN"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 17. Отметить сообщение как прочитанное
Write-Host "17. Отметить сообщение как прочитанное..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/messages/1/mark_as_read/" `
    -Method Post `
    -Headers @{"Authorization" = "Bearer $TOKEN_JANE"} | ConvertTo-Json | Write-Host
Write-Host "`n"

# 18. Поиск профилей по username
Write-Host "18. Поиск профилей по username..." -ForegroundColor Cyan
Invoke-RestMethod -Uri "$BASE_URL/profiles/?username=john&page=1" `
    -Method Get `
    -Headers @{"Authorization" = "Bearer $TOKEN_JANE"} | ConvertTo-Json | Write-Host
Write-Host "`n"

Write-Host "Примеры использования завершены!" -ForegroundColor Green
