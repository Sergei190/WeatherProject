"""
Модуль определения формы для модели City.

Этот модуль содержит класс `CityForm`, который наследуется от `ModelForm`.
Он предоставляет удобный способ создания HTML-формы для ввода и валидации
данных, связанных с моделью `City`, например, для добавления нового города.
"""
from .models import City
from django.forms import ModelForm, TextInput

class CityForm(ModelForm):
    """
        Форма Django для модели City.

        Наследуется от `ModelForm`, автоматически генерируя поля формы на основе
        полей модели `City`. В данном случае используется только поле 'name'.

        Атрибуты:
            Meta (class): Вложенный класс, определяющий метаданные для формы.
                - model (Model): Указывает модель, на основе которой создается форма (City).
                - fields (list): Список полей модели, которые будут включены в форму (['name']).
                - widgets (dict): Словарь, сопоставляющий поля формы с виджетами HTML.
                    В данном случае поле 'name' отображается как TextInput с заданными
                    HTML-атрибутами (класс, имя, ID, плейсхолдер).
        """
    class Meta:
        model = City
        fields = ['name']
        widgets = {'name': TextInput(attrs={
            'class': 'form-control',
            'name': 'city',
            'id': 'city',
            'placeholder': 'Введите город',
        })}