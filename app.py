import os
import sys
from pathlib import Path
from django.conf import settings
from django.core.wsgi import get_wsgi_application
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import path
from django.conf.urls.static import static
from django.core.files.storage import FileSystemStorage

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
        MEDIA_URL='/media/',
        MEDIA_ROOT=BASE_DIR / 'media',
    )

CATEGORIES = [
    {"id": 1, "name": "Веб-розробка", "slug": "web-dev", "count": 2},
    {"id": 2, "name": "Дизайн та UX", "slug": "design", "count": 1},
    {"id": 3, "name": "Бази даних", "slug": "databases", "count": 0},
]

PRODUCTS = [
    {"id": 1, "name": "Курс з React.js", "price": 1200, "category_id": 1, "image_url": None},
    {"id": 2, "name": "Backend на Django", "price": 1500, "category_id": 1, "image_url": None},
    {"id": 3, "name": "Основи Figma", "price": 800, "category_id": 2, "image_url": None},
]


def category_list_view(request):
    return render(request, 'category_list.html', {
        'categories': CATEGORIES,
        'products': PRODUCTS
    })


def category_create_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            slug = name.lower().replace(" ", "-")
            new_cat = {"id": len(CATEGORIES) + 1, "name": name, "slug": slug, "count": 0}
            CATEGORIES.append(new_cat)
            return redirect('home')
    return render(request, 'category_create.html', {})


def category_edit_view(request, slug):
    category = next((cat for cat in CATEGORIES if cat["slug"] == slug), None)
    if category is None:
        return HttpResponse("Категорію не знайдено", status=404)

    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            category["name"] = name
            category["slug"] = name.lower().replace(" ", "-")
            return redirect('home')

    return render(request, 'category_edit.html', {'category': category})


def category_delete_view(request, slug):
    global CATEGORIES
    CATEGORIES = [cat for cat in CATEGORIES if cat["slug"] != slug]
    return redirect('home')


def product_create_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        category_id = request.POST.get('category_id')
        image = request.FILES.get('image')  # Отримуємо завантажене фото

        image_url = None
        if image:
            fs = FileSystemStorage()
            filename = fs.save(image.name, image)
            image_url = fs.url(filename)

        if name and price and category_id:
            cat_id = int(category_id)
            new_prod = {
                "id": len(PRODUCTS) + 1,
                "name": name,
                "price": float(price),
                "category_id": cat_id,
                "image_url": image_url
            }
            PRODUCTS.append(new_prod)

            for cat in CATEGORIES:
                if cat["id"] == cat_id:
                    cat["count"] += 1

            return redirect('home')

    return render(request, 'product_create.html', {'categories': CATEGORIES})


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        return HttpResponse(f"Реєстрація успішна! Вітаємо, {username}.")
    return render(request, 'register.html', {})


def login_view(request):
    if request.method == 'POST':
        return HttpResponse("Вхід успішний!")
    return render(request, 'login.html', {})


def password_reset_view(request):
    return render(request, 'password-reset.html')


urlpatterns = [
    path('', category_list_view, name='home'),
    path('categories/new/', category_create_view, name='category_create'),
    path('categories/<slug:slug>/edit/', category_edit_view, name='category_edit'),
    path('categories/<slug:slug>/delete/', category_delete_view, name='category_delete'),
    path('products/new/', product_create_view, name='product_create'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('password-reset/', password_reset_view, name='password_reset'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

application = get_wsgi_application()

if __name__ == '__main__':
    from django.core.management import execute_from_command_line

    sys.argv = [sys.argv[0], 'runserver', '127.0.0.1:8000']
    execute_from_command_line(sys.argv)