from django.urls import path
from . import views

app_name = 'catalogo'

urlpatterns = [
    path('', views.ler_jogo, name='jogo_lista'),
    path('jogo/novo/', views.jogo_criar, name='jogo_criar'),
    path('jogo/<int:pk>/editar/', views.jogo_editar, name='jogo_editar'),
    path('jogo/<int:pk>/excluir/', views.jogo_excluir, name='jogo_excluir'),
]