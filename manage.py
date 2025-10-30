"""
Модуль запуска административных команд Django.

Этот модуль содержит функцию `main`, которая настраивает переменные
окружения для Django, импортирует и выполняет команды управления
Django (например, `runserver`, `makemigrations`, `migrate`), переданные
через командную строку.

Он служит точкой входа для скрипта `manage.py`, создаваемого при
инициализации проекта Django.
"""

import os
import sys

def main():
    """
    Основная функция для запуска административных задач Django.

    Устанавливает переменную окружения `DJANGO_SETTINGS_MODULE`,
    указывающую на файл настроек проекта ('WeatherProject.settings').
    Затем импортирует `execute_from_command_line` из `django.core.management`
    и передаёт ему аргументы командной строки (`sys.argv`).

    Выполняет обработку исключений ImportError, которое может возникнуть,
    если Django не установлен или не найдено в PYTHONPATH.
    """
    # Устанавливаем переменную окружения для указания модуля настроек Django.
    # Если переменная DJANGO_SETTINGS_MODULE не установлена, Django будет
    # использовать значение по умолчанию.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'WeatherProject.settings')
    try:
        # Импортируем функцию для выполнения команд Django из командной строки.
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Вызываем ImportError с подробным сообщением, если Django не найден.
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # Выполняем команду Django, переданную через командную строку.
    execute_from_command_line(sys.argv)

# Проверяем, запущен ли этот файл напрямую (а не импортирован).
# Если да, то вызываем функцию main.
if __name__ == '__main__':
    main()