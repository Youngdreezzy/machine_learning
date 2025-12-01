from django.urls import path
from . import views

urlpatterns = [
    path('', views.cancer_home, name='cancer_home'),
]