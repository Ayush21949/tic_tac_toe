from django.urls import path
from . import views

urlpatterns = [
    # Path for creating a new game/loading the initial page
    path('', views.new_game, name='new_game'), 
    
    # Path for viewing and playing a specific game
    path('game/<int:game_id>/', views.game_view, name='game_view'),
]