from django.urls import path
from .views import *

app_name = 'menu'

urlpatterns = [
    path('', DrinkListView.as_view(), name='drink_list'),
    path('new/', DrinkCreateView.as_view(), name='drink_create'),
    path('<int:pk>/', DrinkDetailView.as_view(), name='drink_detail'),
    path('<int:pk>/edit/', DrinkUpdateView.as_view(), name='drink_update'),
    path('<int:pk>/delete/', DrinkDeleteView.as_view(), name='drink_delete'),
]