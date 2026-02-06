from django.urls import path
from . import views 

urlpatterns = [
    path('', views.base, name='base'),
    path('ajouter/', views.ajouter_session, name='ajouter_session'),
]
