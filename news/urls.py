from django.urls import path
from news import views

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('create/', views.article_create, name='article_create'),
    path('<int:article_id>/', views.article_detail, name='article_detail'),
    path('my-articles/', views.my_articles, name='my_articles'),
    path('<int:article_id>/delete/', views.article_delete, name='article_delete'),
]