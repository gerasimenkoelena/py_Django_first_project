import os

from django.http import HttpResponse
from django.shortcuts import render, reverse
from datetime import datetime



def home_view(request):
    template_name = 'app/home.html'
    # впишите правильные адреса страниц, используя
    # функцию `reverse`
    pages = {
        'Главная страница': reverse('home'),
        'Показать текущее время': reverse('time'),
        'Показать содержимое рабочей директории': reverse('workdir')
    }
    
    context = {
        'pages': pages
    }
    return render(request, template_name, context)


def time_view(request):
    current_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    msg = f'Текущее время: {current_time}'
    return HttpResponse(msg)


def workdir_view(request):
    files = '\n'.join(os.listdir('.'))
    msg = f'Список файлов в рабочей директории:\n {files}'
    return HttpResponse(msg)
