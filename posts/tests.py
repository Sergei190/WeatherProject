import requests
from django.test import TestCase, Client
from django.urls import reverse
from unittest.mock import patch # Импортируем mock для подмены внешнего API
from .models import City
from .forms import CityForm

class WeatherViewTestCase(TestCase):
    def setUp(self):
        """Устанавливает фикстуры перед выполнением каждого теста."""
        self.client = Client()
        self.url = reverse('index') # Получаем URL по имени

    @patch('posts.views.requests.get')  # Подменяем requests.get в модуле views
    def test_index_view_with_existing_city(self, mock_get):
        """
        Тестирует, что представление index отображает погоду для существующего города в базе данных.
        """
        # Создаем тестовый город в базе данных
        existing_city_name = 'London'
        City.objects.create(name=existing_city_name)

        # Настраиваем mock-объект для возврата фиктивного ответа API
        mock_response_data = {
            'name': existing_city_name,
            'main': {'temp': 15.5},  # Температура в Цельсиях (предполагая &units=metric)
            'weather': [{'icon': '01d'}]  # Код иконки
        }
        # Мокируем объект Response
        # ИСПРАВЛЕНО: добавлен self к lambda для raise_for_status
        mock_response = type('obj', (object,), {
            'json': lambda self: mock_response_data,
            'raise_for_status': lambda self: None,  # <-- Исправлено
            'status_code': 200
        })()
        mock_get.return_value = mock_response

        # Выполняем GET-запрос к представлению
        response = self.client.get(self.url)

        # Проверяем статус ответа
        self.assertEqual(response.status_code, 200)

        # Проверяем, что используем правильный шаблон
        self.assertTemplateUsed(response, 'weather/index.html')

        # Проверяем, что данные о погоде переданы в контекст (теперь как 'city_info')
        self.assertIn('city_info', response.context)  # Проверяем наличие ключа
        city_info = response.context['city_info']
        # Проверяем, что это словарь, а не список
        self.assertIsInstance(city_info, dict)
        # Проверяем содержимое словаря
        self.assertEqual(city_info['city'], existing_city_name)
        # ИСПРАВЛЕНО: Ожидаем 16, так как round(15.5) -> 16 (округление к ближайшему чётному)
        self.assertEqual(city_info['temp'], 16)  # Проверяем округление

        # Проверяем, что форма передана в контекст
        self.assertIn('form', response.context)
        self.assertIsInstance(response.context['form'], CityForm)

    @patch('posts.views.requests.get')  # Подменяем requests.get
    def test_index_view_post_adds_single_city(self, mock_get):
        """
        Тестирует, что POST-запрос добавляет новый город в базу данных,
        удаляет старый, и отображает погоду для нового.
        """
        # Сначала добавим один город в базу данных
        old_city_name = 'Paris'
        City.objects.create(name=old_city_name)

        # Настраиваем mock-объект для нового города 'Moscow'
        new_city_name = 'Moscow'
        mock_response_data = {
            'name': new_city_name,
            'main': {'temp': 5.0},
            'weather': [{'icon': '02n'}]
        }
        # Мокируем объект Response
        # ИСПРАВЛЕНО: добавлен self к lambda для raise_for_status
        mock_response = type('obj', (object,), {
            'json': lambda self: mock_response_data,
            'raise_for_status': lambda self: None,  # <-- Исправлено
            'status_code': 200
        })()
        mock_get.return_value = mock_response

        # Выполняем POST-запрос с новым городом
        post_data = {'name': new_city_name}
        response = self.client.post(self.url, post_data)

        # Проверяем статус ответа
        self.assertEqual(response.status_code, 200)

        # Проверяем, что в базе данных теперь только один город - Moscow
        cities_in_db = City.objects.all()
        self.assertEqual(cities_in_db.count(), 1)
        self.assertEqual(cities_in_db.first().name, new_city_name)

        # Проверяем, что данные о погоде для Moscow переданы в контекст как словарь city_info
        self.assertIn('city_info', response.context)
        city_info = response.context['city_info']
        # Проверяем, что это словарь
        self.assertIsInstance(city_info, dict)
        # Проверяем содержимое
        self.assertEqual(city_info['city'], new_city_name)
        self.assertEqual(city_info['temp'], 5)

        # Проверяем, что форма передана
        self.assertIn('form', response.context)

    @patch('posts.views.requests.get')
    def test_index_view_post_form_invalid(self, mock_get):
        """
        Тестирует, что POST-запрос с невалидной формой не добавляет город
        и отображает ошибку.
        """
        # Выполняем POST-запрос с пустым значением (форма должна быть невалидной)
        post_data = {'name': ''} # Пустое имя - невалидно
        response = self.client.post(self.url, post_data)

        # Проверяем статус ответа
        self.assertEqual(response.status_code, 200)

        # Проверяем, что форма в контексте содержит ошибки
        self.assertIn('form', response.context)
        self.assertTrue(response.context['form'].errors) # Проверяем, что есть ошибки

        # Проверяем, что в базе данных не появилось новых городов (если до этого их не было)
        self.assertEqual(City.objects.count(), 0)

        # Проверяем, что сообщение об ошибке передано в контекст (если вы его добавите в код)
        # self.assertIn('error', response.context)
        # self.assertEqual(response.context['error'], "Форма содержит ошибки.")

    @patch('posts.views.requests.get')
    def test_index_view_api_timeout_error(self, mock_get):
        """
        Тестирует, как представление обрабатывает таймаут при запросе к API.
        """
        import requests
        # Сначала добавим город в базу, который вызовет таймаут
        timeout_city_name = 'TimeoutCity'
        City.objects.create(name=timeout_city_name)

        # Настраиваем mock, чтобы он выбрасывал ReadTimeout
        mock_get.side_effect = requests.exceptions.ReadTimeout()

        response = self.client.get(self.url)

        # Проверяем статус ответа
        self.assertEqual(response.status_code, 200)

        # Проверяем, что сообщение об ошибке передано в контекст
        # В вашем коде с try/except это будет в 'error'
        self.assertIn('error', response.context)
        self.assertIn('Timeout', response.context['error'])  # Проверяем наличие части сообщения
        # Также убедимся, что city_info пустой или None (в случае ошибки)
        city_info = response.context.get('city_info')
        self.assertIsNone(city_info)  # или self.assertEqual(city_info, {}), если вы инициализируете пустым словарем

    @patch('posts.views.requests.get')
    def test_index_view_api_general_error(self, mock_get):
        """
        Тестирует, как представление обрабатывает общую ошибку запроса (например, 404 Not Found).
        """
        import requests
        # Сначала добавим город в базу, который вызовет ошибку
        error_city_name = 'ErrorCity'
        City.objects.create(name=error_city_name)

        # Настраиваем mock, чтобы raise_for_status выбрасывал HTTPError (например, 404)
        # Создаем мок-объект Response
        # ИСПРАВЛЕНО: добавлен self к lambda для raise_for_status
        mock_response = type('obj', (object,), {
            'raise_for_status': lambda self: (_ for _ in ()).throw(requests.exceptions.HTTPError("404 Client Error")),
            # Используем генератор для выбрасывания исключения
            'status_code': 404  # Указываем статус
        })()
        mock_get.return_value = mock_response

        response = self.client.get(self.url)

        # Проверяем статус ответа
        self.assertEqual(response.status_code, 200)

        # Проверяем, что сообщение об ошибке передано в контекст
        self.assertIn('error', response.context)
        self.assertIn('404', response.context['error'])  # Проверяем наличие части сообщения
        # Также убедимся, что city_info пустой или None (в случае ошибки)
        city_info = response.context.get('city_info')
        self.assertIsNone(city_info)  # или self.assertEqual(city_info, {}), если вы инициализируете пустым словарем

    def tearDown(self):
        """Очищает после выполнения каждого теста."""
        City.objects.all().delete()
