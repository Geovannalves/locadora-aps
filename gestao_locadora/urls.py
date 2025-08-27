# gestao_locadora/urls.py
from django.contrib import admin
from django.urls import path, include # Adicione 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('locadora.urls')), # Inclui as URLs do app locadora
]