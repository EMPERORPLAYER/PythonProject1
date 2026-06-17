import os
import sys
from pathlib import Path
from django.conf import settings
from django.core.wsgi import get_wsgi_application
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import path, include

BASE_DIR = Path(__file__).resolve().parent

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='django-insecure-super-secret-key-for-local-dev',
        ROOT_URLCONF=__name__,
        TEMPLATES=[
            {
                'BACKEND': 'django.template.backends.django.DjangoTemplates',
                'DIRS': [
                    BASE_DIR / 'templates',
                    BASE_DIR / 'users' / 'templates',
                ],
                'APP_DIRS': True,
            },
        ],
        ALLOWED_HOSTS=['*'],
    )

CATEGORIES = [
    {"id": 1, "name": "Веб-розробка", "slug": "web-dev", "count": 12},
    {"id": 2, "name": "Дизайн та UX", "slug": "design", "count": 8},
    {"id": 3, "name": "Бази даних", "slug": "databases", "count": 5},
]


def home_view(request):
    return redirect('users:category_list')


def category_list_view(request):
    return render(request, 'category_list.html', {'categories': CATEGORIES})


def category_create_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            slug = name.lower().replace(" ", "-")
            new_cat = {"id": len(CATEGORIES) + 1, "name": name, "slug": slug, "count": 0}
            CATEGORIES.append(new_cat)
            return redirect('users:category_list')

    return render(request, 'category_create.html', {})


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        return HttpResponse(f"Реєстрація успішна! Вітаємо, {username}.")
    return render(request, 'register.html', {})


def login_view(request):
    if request.method == 'POST':
        return HttpResponse("Вхід успішний!")
    return render(request, 'login.html', {})


def password_reset_view(request): return HttpResponse("Сторінка скидання пароля")


def password_reset_done_view(request): return HttpResponse("Посилання надіслано")


users_patterns = [
    path('', category_list_view, name='category_list'),
    path('categories/new/', category_create_view, name='category_create'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('password-reset/', password_reset_view, name='password_reset'),
    path('password-reset/done/', password_reset_done_view, name='password_reset_done'),
]

urlpatterns = [
    path('', home_view, name='home'),
    path('categories/', include((users_patterns, 'users'), namespace='users')),
]

application = get_wsgi_application()

if __name__ == '__main__':
    from django.core.management import execute_from_command_line
    sys.argv = [sys.argv[0], 'runserver', '127.0.0.1:8000']
    execute_from_command_line(sys.argv)