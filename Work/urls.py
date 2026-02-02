from django.urls import path
from Employee import views

urlpatterns = [
    path('empdr/', views.directory),
]