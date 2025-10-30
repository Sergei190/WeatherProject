"""
Модуль представлений Django для приложения 'posts'.

Этот модуль содержит функцию `index`, которая обрабатывает HTTP-запросы
(GET и POST) для главной страницы приложения, отображающей погоду
для введённого пользователем города.
"""

import requests
from django.shortcuts import render
from .models import City
from .forms import CityForm

def index(request):
    """
    Представление Django для отображения погоды по названию города.

    Обрабатывает GET- и POST-запросы.
    - GET: Отображает форму для ввода города и, если в базе данных есть
      сохранённый город, отображает для него погоду.
    - POST: Принимает введённый пользователем город, валидирует его,
      сохраняет в базу данных (удаляя предыдущий), и отображает погоду
      для нового города или ошибку.

    Использует API OpenWeatherMap для получения данных о погоде.

    Args:
        request (HttpRequest): Объект запроса Django.

    Returns:
        HttpResponse: Объект ответа Django, отображающий отрендеренный
        шаблон 'weather/index.html' с контекстом, содержащим форму,
        данные о погоде (если доступны) и сообщение об ошибке (если
        произошла ошибка при валидации формы или получении данных от API).
    """
    appid = 'f3ef80bd960f4b7d87fa319f1f13bf51'
    url = 'https://api.openweathermap.org/data/2.5/weather?q={}&units=metric&appid=' + appid

    # Инициализируем переменные
    form = CityForm()
    city_info = None  # Для одного города
    error_message = ""

    # Обработка POST-запроса (добавление города)
    if request.method == 'POST':
        form = CityForm(request.POST)
        if form.is_valid():
            # Удаляем все существующие записи из базы данных (оставим только один город)
            City.objects.all().delete()

            # Сохраняем новый город
            new_city = form.save()

            # Получаем данные погоды для нового города
            try:
                res = requests.get(url.format(new_city.name), timeout=10)
                res.raise_for_status() # <-- Это вызовет исключение для статусов 4xx/5xx
                data = res.json()

                city_info = {
                    'city': data['name'],
                    'temp': round(data['main']['temp']),
                    'icon': data['weather'][0]['icon']
                }

            except requests.exceptions.ReadTimeout:
                error_message = f"Ошибка таймаута при получении данных для города {new_city.name}."
            except requests.exceptions.RequestException as e:
                # Обрабатывает HTTPError и другие ошибки requests
                error_message = f"Ошибка при получении данных для города {new_city.name}: {e}"
            except KeyError as e:
                # Обрабатывает ошибки, если ключи не найдены в JSON
                error_message = f"Ошибка обработки данных для города {new_city.name}: {e}"

        else:
            error_message = "Форма содержит ошибки."

    # Получаем последний город из базы данных (если есть) и получаем для него погоду
    # (или используем city_info, если он был установлен в POST)
    if not city_info and not error_message: # Если в POST не было ошибки и не было данных
        last_city = City.objects.last() # Получаем последний добавленный город
        if last_city:
            try:
                res = requests.get(url.format(last_city.name), timeout=10)
                res.raise_for_status()
                data = res.json()

                city_info = {
                    'city': data['name'],
                    'temp': round(data['main']['temp']),
                    'icon': data['weather'][0]['icon']
                }
            except requests.exceptions.ReadTimeout:
                error_message = f"Ошибка таймаута при получении данных для города {last_city.name}."
            except requests.exceptions.RequestException as e:
                error_message = f"Ошибка при получении данных для города {last_city.name}: {e}"
            except KeyError as e:
                error_message = f"Ошибка обработки данных для города {last_city.name}: {e}"


    context = {
        "form": form,
        "city_info": city_info, # Передаем один словарь
        "error": error_message
    }

    return render(request, 'weather/index.html', context)