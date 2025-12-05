from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from .models import Profile, Match, Message

User = get_user_model()

class UserRegistrationTestCase(APITestCase):
    """Тесты для регистрации пользователя."""
    
    def test_register_user_success(self):
        """Успешная регистрация пользователя."""
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'TestPass123!',
            'password2': 'TestPass123!',
            'first_name': 'Test',
            'last_name': 'User'
        }
        response = self.client.post('/api/register/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(response.data['username'], 'testuser')
    
    def test_register_user_password_mismatch(self):
        """Регистрация с несовпадающими паролями."""
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'TestPass123!',
            'password2': 'TestPass456!',
        }
        response = self.client.post('/api/register/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_register_duplicate_username(self):
        """Регистрация с существующим username."""
        User.objects.create_user(username='testuser', password='TestPass123!')
        data = {
            'username': 'testuser',
            'email': 'test2@example.com',
            'password': 'TestPass123!',
            'password2': 'TestPass123!',
        }
        response = self.client.post('/api/register/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

class ProfileTestCase(APITestCase):
    """Тесты для Profile эндпоинтов."""
    
    def setUp(self):
        """Подготовка данных для тестов."""
        self.user1 = User.objects.create_user(
            username='john',
            email='john@example.com',
            password='TestPass123!'
        )
        self.user2 = User.objects.create_user(
            username='jane',
            email='jane@example.com',
            password='TestPass456!'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user1)
    
    def test_list_profiles(self):
        """Получить список профилей."""
        response = self.client.get('/api/profiles/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
    
    def test_get_profile_detail(self):
        """Получить профиль по ID."""
        response = self.client.get(f'/api/profiles/{self.user1.profile.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'john')
    
    def test_update_own_profile(self):
        """Обновить свой профиль."""
        data = {
            'bio': 'Новая биография',
            'age': 30,
            'location': 'Москва'
        }
        response = self.client.put(f'/api/profiles/{self.user1.profile.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['bio'], 'Новая биография')
    
    def test_cannot_update_other_profile(self):
        """Не может обновить чужой профиль."""
        data = {'bio': 'Попытка изменить чужой профиль'}
        response = self.client.put(f'/api/profiles/{self.user2.profile.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_search_profiles_by_username(self):
        """Поиск профилей по username."""
        response = self.client.get('/api/profiles/?username=jane')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['username'], 'jane')
    
    def test_like_profile(self):
        """Лайкнуть профиль (создать матч)."""
        response = self.client.post(f'/api/profiles/{self.user2.profile.id}/like/')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Match.objects.count(), 1)
    
    def test_cannot_like_own_profile(self):
        """Не может лайкнуть свой профиль."""
        response = self.client.post(f'/api/profiles/{self.user1.profile.id}/like/')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_mutual_like(self):
        """Проверить взаимный лайк."""
        self.client.post(f'/api/profiles/{self.user2.profile.id}/like/')
        
        self.client.force_authenticate(user=self.user2)
        response = self.client.post(f'/api/profiles/{self.user1.profile.id}/like/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        match = Match.objects.get(from_profile=self.user1.profile, to_profile=self.user2.profile)
        self.assertTrue(match.is_mutual)

class MatchTestCase(APITestCase):
    """Тесты для Match эндпоинтов."""
    
    def setUp(self):
        """Подготовка данных для тестов."""
        self.user1 = User.objects.create_user(
            username='john',
            password='TestPass123!'
        )
        self.user2 = User.objects.create_user(
            username='jane',
            password='TestPass456!'
        )
        self.user3 = User.objects.create_user(
            username='bob',
            password='TestPass789!'
        )
        
        # Создать матчи
        Match.objects.create(
            from_profile=self.user1.profile,
            to_profile=self.user2.profile,
            is_mutual=True
        )
        Match.objects.create(
            from_profile=self.user2.profile,
            to_profile=self.user1.profile,
            is_mutual=True
        )
        Match.objects.create(
            from_profile=self.user1.profile,
            to_profile=self.user3.profile,
            is_mutual=False
        )
        
        self.client = APIClient()
        self.client.force_authenticate(user=self.user1)
    
    def test_list_matches(self):
        """Получить список матчей текущего пользователя."""
        response = self.client.get('/api/matches/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # user1 имеет 2 матча (отправленные и полученные)
        self.assertEqual(len(response.data['results']), 3)
    
    def test_get_mutual_matches(self):
        """Получить только взаимные матчи."""
        response = self.client.get('/api/matches/mutual/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data
        for match in results:
            self.assertTrue(match['is_mutual'])

class MessageTestCase(APITestCase):
    """Тесты для Message эндпоинтов."""
    
    def setUp(self):
        """Подготовка данных для тестов."""
        self.user1 = User.objects.create_user(
            username='john',
            password='TestPass123!'
        )
        self.user2 = User.objects.create_user(
            username='jane',
            password='TestPass456!'
        )
        
        self.client = APIClient()
        self.client.force_authenticate(user=self.user1)
    
    def test_send_message(self):
        """Отправить сообщение."""
        data = {
            'receiver': self.user2.profile.id,
            'content': 'Привет, Jane!'
        }
        response = self.client.post('/api/messages/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Message.objects.count(), 1)
        self.assertFalse(response.data['read'])
    
    def test_get_messages(self):
        """Получить сообщения пользователя."""
        Message.objects.create(
            sender=self.user1.profile,
            receiver=self.user2.profile,
            content='Привет!'
        )
        Message.objects.create(
            sender=self.user2.profile,
            receiver=self.user1.profile,
            content='Привет тебе!'
        )
        
        response = self.client.get('/api/messages/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
    
    def test_get_inbox(self):
        """Получить входящие непрочитанные сообщения."""
        Message.objects.create(
            sender=self.user2.profile,
            receiver=self.user1.profile,
            content='Входящее сообщение',
            read=False
        )
        Message.objects.create(
            sender=self.user1.profile,
            receiver=self.user2.profile,
            content='Исходящее сообщение',
            read=False
        )
        
        response = self.client.get('/api/messages/inbox/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['content'], 'Входящее сообщение')
    
    def test_mark_message_as_read(self):
        """Отметить сообщение как прочитанное."""
        message = Message.objects.create(
            sender=self.user2.profile,
            receiver=self.user1.profile,
            content='Тестовое сообщение',
            read=False
        )
        
        response = self.client.post(f'/api/messages/{message.id}/mark_as_read/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        message.refresh_from_db()
        self.assertTrue(message.read)

class PaginationTestCase(APITestCase):
    """Тесты для пагинации."""
    
    def setUp(self):
        """Создать много профилей для тестирования пагинации."""
        self.user = User.objects.create_user(
            username='testuser',
            password='TestPass123!'
        )
        for i in range(15):
            User.objects.create_user(
                username=f'user{i}',
                password='TestPass123!'
            )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
    
    def test_pagination_default_page_size(self):
        """Проверить стандартный размер страницы (10 элементов)."""
        response = self.client.get('/api/profiles/?page=1')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 10)
        self.assertIsNotNone(response.data['next'])
    
    def test_pagination_second_page(self):
        """Проверить вторую страницу пагинации."""
        response = self.client.get('/api/profiles/?page=2')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreater(len(response.data['results']), 0)
    
    def test_messages_pagination(self):
        """Проверить пагинацию для сообщений."""
        user2 = User.objects.create_user(
            username='user_recipient',
            password='TestPass123!'
        )
        
        for i in range(15):
            Message.objects.create(
                sender=self.user.profile,
                receiver=user2.profile,
                content=f'Сообщение {i}'
            )
        
        response = self.client.get('/api/messages/?page=1')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 10)

class AuthenticationTestCase(APITestCase):
    """Тесты для аутентификации."""
    
    def setUp(self):
        """Подготовка данных."""
        self.user = User.objects.create_user(
            username='testuser',
            password='TestPass123!'
        )
    
    def test_get_token(self):
        """Получить JWT токен."""
        data = {
            'username': 'testuser',
            'password': 'TestPass123!'
        }
        response = self.client.post('/api/token/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
    
    def test_invalid_credentials(self):
        """Ошибка при неверных учётных данных."""
        data = {
            'username': 'testuser',
            'password': 'WrongPassword'
        }
        response = self.client.post('/api/token/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_access_protected_endpoint_without_token(self):
        """Ошибка при доступе без токена."""
        response = self.client.get('/api/me/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_access_protected_endpoint_with_token(self):
        """Успешный доступ с токеном."""
        data = {
            'username': 'testuser',
            'password': 'TestPass123!'
        }
        token_response = self.client.post('/api/token/', data, format='json')
        token = token_response.data['access']
        
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        response = self.client.get('/api/me/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'testuser')
    
    def test_refresh_token(self):
        """Обновить access токен."""
        data = {
            'username': 'testuser',
            'password': 'TestPass123!'
        }
        token_response = self.client.post('/api/token/', data, format='json')
        refresh = token_response.data['refresh']
        
        refresh_data = {'refresh': refresh}
        refresh_response = self.client.post('/api/token/refresh/', refresh_data, format='json')
        self.assertEqual(refresh_response.status_code, status.HTTP_200_OK)
        self.assertIn('access', refresh_response.data)
