from django.urls import path
from . import views

urlpatterns = [
    path('api/', views.get_friendly_answer, name='get_friendly_answer'),
]