from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('propos', views.propos, name='propos'),
    path('projets', views.projets, name='projets'),
]
