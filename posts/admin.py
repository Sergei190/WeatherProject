"""
Модуль настроек администратора Django для приложения 'posts'.

Этот модуль регистрирует модель City в интерфейсе администратора Django,
что позволяет управлять объектами City (просматривать, добавлять, изменять,
удалять) через веб-интерфейс администратора.
"""

from django.contrib import admin
from .models import City

admin.site.register(City)