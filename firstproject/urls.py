from django.contrib import admin
from django.urls import path
from passgen import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('password/', views.passgen, name='passgen'),
    path('history/', views.history, name='history'),
    path('clear_history/', views.clear_history, name='clear_history'),
    path('admin/', admin.site.urls),
]