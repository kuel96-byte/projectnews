from django import forms
from .models import Article

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите заголовок статьи'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Введите текст статьи',
                'rows': 10
            }),
        }
        labels = {
            'title': 'Заголовок',
            'content': 'Текст статьи',
        }
        error_messages = {
            'title': {
                'required': 'Пожалуйста, введите заголовок статьи'
            },
            'content': {
                'required': 'Пожалуйста, введите текст статьи'
            },
        }
