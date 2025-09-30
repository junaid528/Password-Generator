from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login, authenticate, logout as auth_logout
from django.contrib.auth.decorators import login_required
from .models import PasswordHistory
import random

def home(request):
    return render(request, 'home.html')

def history(request):
    password_history = request.session.get('password_history', [])
    return render(request, 'history.html', {'password_history': password_history})

def clear_history(request):
    request.session['password_history'] = []
    return render(request, 'history.html', {'password_history': []})

def passgen(request):
    char = list('abcdefghijklmnopqrstuvwxyz')
    if request.GET.get('uppercase'):
        char.extend(list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'))
    if request.GET.get('special'):
        char.extend(list('!@#$%^&*()_+'))
    if request.GET.get('numbers'):
        char.extend(list('1234567890'))
    length = int(request.GET.get('length', 10))
    custom_chars = request.GET.get('customChars', '')
    password = custom_chars
    remaining_length = length - len(custom_chars)
    if remaining_length < 0:
        remaining_length = 0
    password += ''.join(random.choice(char) for _ in range(remaining_length))

    # Store password in session history
    password_history = request.session.get('password_history', [])
    password_history.insert(0, password)
    request.session['password_history'] = password_history

    return render(request, 'password.html', {'password': password})