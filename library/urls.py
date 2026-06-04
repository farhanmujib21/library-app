from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('katalog/', views.katalog, name='katalog'),
    path('buku/<int:pk>/', views.detail_buku, name='detail_buku'),
]