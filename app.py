import os
import sys
from django.conf import settings
from django.core.wsgi import get_wsgi_application
from django.http import HttpResponse
from django.shortcuts import render
from django.urls import path


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='django-insecure-super-secret-key-for-local-dev',
        ROOT_URLCONF=__name__,
        TEMPLATES=[
            {
                'BACKEND': 'django.template.backends.django.DjangoTemplates',
                'DIRS': [os.path.join(BASE_DIR, 'templates')],
                'APP_DIRS': True,
            },
        ],
        ALLOWED_HOSTS=['*'],
    )



def home_view(request):
    return render(request, 'index.html')



def register_view(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')


        if password != confirm_password:
            return HttpResponse("Помилка: Паролі не збігаються!", status=400)


        print(f"Django отримав нового користувача: {username} ({email})")

        return HttpResponse(f"Реєстрація успішна через Django! Вітаємо, {username}.")


    return render(request, 'register.html')


# ==========================================
# 3. МАРШРУТИ (URLS)
# ==========================================
urlpatterns = [
    path('', home_view, name='home'),
    path('register', register_view, name='register'),
]


application = get_wsgi_application()


if __name__ == '__main__':
    from django.core.management import execute_from_command_line


    sys.argv = [sys.argv[0], 'runserver', '127.0.0.1:8000']
    execute_from_command_line(sys.argv)