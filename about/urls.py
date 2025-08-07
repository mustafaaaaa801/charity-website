from django.urls import path
from . import views

app_name = 'about'

urlpatterns = [
    path('', views.about_us, name='about_us'),
    path('mission/', views.our_mission, name='mission'),
    path('team/', views.our_team, name='team'),
]

