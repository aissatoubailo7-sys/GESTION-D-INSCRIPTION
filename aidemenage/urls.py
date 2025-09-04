from django.urls import path
from .views import index,inscription

urlpatterns = [
    path("",index,name="accueil"),
    path("inscription/",inscription,name="ajouter"),

]