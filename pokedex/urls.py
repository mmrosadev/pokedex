from django.urls import path
from . import views

urlpatterns = [
    path('', views.load_pokemons, name='load_pokemons'),
    path('pokemon/<int:pokemon_id>/', views.load_pokemon_details, name='load_pokemon_details')
]