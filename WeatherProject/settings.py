"""
Конфигурационный файл настроек Django для проекта WeatherProject.

Этот файл содержит все основные настройки для запуска Django-проекта.
Он генерируется автоматически командой `django-admin startproject`,
а затем может быть изменён вручную для настройки конкретного проекта.

Важно: Этот файл содержит чувствительные настройки, такие как SECRET_KEY.
Не храните его в открытом репозитории и ограничьте доступ к нему в
производственной среде.
"""

# Импортируем Path из pathlib для удобной работы с путями к файлам и директориям.
from pathlib import Path

# Определяем базовую директорию проекта (папка, содержащая manage.py).
# BASE_DIR используется для построения абсолютных путей к другим ресурсам.
BASE_DIR = Path(__file__).resolve().parent.parent


# --- Быстрые настройки для разработки (НЕ подходят для продакшена) ---
# См. https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# Ключ безопасности. Используется для криптографических подписей.
# ВНИМАНИЕ: Не используйте этот ключ в продакшене! Сгенерируйте новый.
SECRET_KEY = 'django-insecure-14sbwlwp@sffn+9vb%^tizh3+9$k5q*s30uwtl07y4z=9svpcj'

# Режим отладки. Если True, Django показывает подробные трейсбеки ошибок.
# ВНИМАНИЕ: Обязательно установите в False для продакшена!
DEBUG = True

# Список хостов/доменов, которые может обслуживать Django.
# Пустой список означает, что ни один хост не разрешён (безопасно для разработки).
ALLOWED_HOSTS = []


# --- Определение приложений ---

# Список приложений Django, включённых в этот проект.
# Каждое приложение добавляет свои модели, представления, URL и т.д.
INSTALLED_APPS = [
    'django.contrib.admin',        # Встроенный интерфейс администратора
    'django.contrib.auth',         # Система аутентификации
    'django.contrib.contenttypes', # Фреймворк для типов содержимого
    'django.contrib.sessions',     # Фреймворк сессий
    'django.contrib.messages',     # Фреймворк сообщений
    'django.contrib.staticfiles',  # Управление статическими файлами
    'posts',                       # Наше пользовательское приложение
]


# --- Промежуточное программное обеспечение (Middleware) ---

# Список middleware-классов, которые Django использует для обработки запросов и ответов.
# Выполняются в порядке определения.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',        # Безопасность
    'django.contrib.sessions.middleware.SessionMiddleware', # Сессии
    'django.middleware.common.CommonMiddleware',            # Общие функции
    'django.middleware.csrf.CsrfViewMiddleware',            # Защита от CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware', # Аутентификация
    'django.contrib.messages.middleware.MessageMiddleware',    # Сообщения
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Защита от clickjacking
]


# --- Основные настройки ---

# Указывает путь к файлу URL-маршрутов основного проекта.
ROOT_URLCONF = 'WeatherProject.urls'

# Конфигурация обработки шаблонов.
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates', # Используем шаблоны Django
        'DIRS': [], # Список директорий, где Django будет искать шаблоны (помимо app_dirs)
        'APP_DIRS': True, # Искать шаблоны в подкаталогах 'templates' установленных приложений
        'OPTIONS': {
            'context_processors': [ # Процессоры контекста, добавляющие переменные в шаблоны
                'django.template.context_processors.request', # Добавляет объект request
                'django.contrib.auth.context_processors.auth', # Добавляет информацию об аутентификации
                'django.contrib.messages.context_processors.messages', # Добавляет сообщения
            ],
        },
    },
]

# Указывает путь к WSGI-приложению, используемому веб-серверами.
WSGI_APPLICATION = 'WeatherProject.wsgi.application'


# --- Настройки базы данных ---
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

# Конфигурация подключений к базам данных.
# 'default' - это основное подключение.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3', # Используем SQLite (файловая БД)
        'NAME': BASE_DIR / 'db.sqlite3',        # Путь к файлу базы данных
    }
}


# --- Проверка паролей ---
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

# Список валидаторов, проверяющих надёжность паролей пользователей.
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
        # Проверяет, не похож ли пароль на данные пользователя (имя, email и т.д.)
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        # Проверяет минимальную длину пароля (по умолчанию 8)
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
        # Проверяет, не является ли пароль слишком распространённым
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
        # Проверяет, не состоит ли пароль только из цифр
    },
]


# --- Интернационализация (i18n) и локализация (l10n) ---
# https://docs.djangoproject.com/en/5.2/topics/i18n/

# Код языка по умолчанию для этого сайта.
LANGUAGE_CODE = 'en-us'

# Часовой пояс, используемый Django.
TIME_ZONE = 'UTC'

# Включить поддержку интернационализации (переводов)?
USE_I18N = True

# Включить поддержку часовых поясов?
USE_TZ = True


# --- Статические файлы (CSS, JavaScript, Изображения) ---
# https://docs.djangoproject.com/en/5.2/howto/static-files/

# URL-префикс для статических файлов.
STATIC_URL = 'static/'


# --- Тип поля первичного ключа по умолчанию ---
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

# Тип поля, используемого по умолчанию для автоматических первичных ключей
# в моделях, созданных с помощью `makemigrations`.
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
