from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),

    # CRUD Buku
    path('buku/', views.buku_list, name='buku_list'),
    path('buku/tambah/', views.buku_tambah, name='buku_tambah'),
    path('buku/edit/<int:pk>/', views.buku_edit, name='buku_edit'),
    path('buku/hapus/<int:pk>/', views.buku_hapus, name='buku_hapus'),

    # CRUD Kategori
    path('kategori/', views.kategori_list, name='kategori_list'),
    path('kategori/tambah/', views.kategori_tambah, name='kategori_tambah'),
    path('kategori/edit/<int:pk>/', views.kategori_edit, name='kategori_edit'),
    path('kategori/hapus/<int:pk>/', views.kategori_hapus, name='kategori_hapus'),

    # CRUD Member
    path('member/', views.member_list, name='member_list'),
    path('member/tambah/', views.member_tambah, name='member_tambah'),
    path('member/edit/<int:pk>/', views.member_edit, name='member_edit'),
    path('member/hapus/<int:pk>/', views.member_hapus, name='member_hapus'),
]