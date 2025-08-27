# locadora/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_emprestimos, name='lista_emprestimos'),
    path('emprestimo/<int:pk>/', views.detalhe_emprestimo, name='detalhe_emprestimo'),
    path('emprestimo/<int:pk>/finalizar/', views.finalizar_emprestimo, name='finalizar_emprestimo'),
    path('novo/', views.criar_emprestimo, name='criar_emprestimo'),
]