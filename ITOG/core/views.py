from django.shortcuts import render
from menu.models import Drink, Category


def home(request):
    return render(request, 'core/home.html', {
        'drinks_count': Drink.objects.count(),
    })


def stats(request):
    return render(request, 'core/stats.html', {
        'drinks_count': Drink.objects.count(),
        'categories': Category.objects.all(),
    })