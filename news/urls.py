from django.urls import path
from news import views

urlpatterns = [
    path('create/', views.article_create, name='article_create'),
    path('detail/<int:article_id>/', views.article_detail, name='article_detail'),
]