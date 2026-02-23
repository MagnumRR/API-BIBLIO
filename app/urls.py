from django.contrib import admin
from django.urls import path
# Importar o módulo "http"
from django.http import JsonResponse
# Importas as views criadas
from biblio.views import book_list_create_view, book_detail_view

# Endpoints
urlpatterns = [
    path('admin/', admin.site.urls),
    path('titles/',book_list_create_view, name='book-list'),
    path('titles/<int:pk>/', book_detail_view, name='book-detail'),
]

