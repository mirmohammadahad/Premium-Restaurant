from django.shortcuts import render

from .models import Category


def menu_page(request):
    categories = Category.objects.filter(is_active=True).prefetch_related('items')
    return render(request, 'menu/menu.html', {'categories': categories})