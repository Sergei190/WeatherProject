"""
Конфигурационный файл ASGI для проекта WeatherProject.

Этот модуль предоставляет точку входа для ASGI-совместимых веб-серверов,
позволяя им взаимодействовать с Django-приложением. Он устанавливает
переменную окружения `DJANGO_SETTINGS_MODULE`, указывающую на файл
настроек проекта, и экспортирует callable-объект `application`, который
сервер будет использовать для обработки запросов.

ASGI (Asynchronous Server Gateway Interface) — это стандарт для асинхронного
взаимодействия между Python-веб-фреймворками и серверами.
"""

import os

from django.core.asgi import get_asgi_application

# Устанавливаем переменную окружения для указания модуля настроек Django.
# Это обязательный шаг, чтобы Django мог загрузить правильные настройки.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'WeatherProject.settings')

# Получаем стандартный ASGI-обработчик Django.
application = get_asgi_application()