from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from .forms import RegisterForm, LoginForm
from django.contrib.auth.views import LoginView


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Аккаунт {user.username} создан!')
            return redirect('profile')
        else:
            messages.error(request, 'Ошибка в форме')
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})

def profile(request):
    return render(request, 'users/profile.html', {'user': request.user})

def user_logout(request):
    logout(request)
    return redirect('register')


def user_login(request):
    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль')
    else:
        form = LoginForm()

    return render(request, 'users/login.html', {'form': form})