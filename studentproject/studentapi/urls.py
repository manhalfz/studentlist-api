from django.urls import path
from . import views  # import views from current app

urlpatterns = [
    path('', views.home, name='home'),  # home page
]
