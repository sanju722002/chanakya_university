from django.urls import path
from .views import *

urlpatterns = [
    path('transport/', transport_list),
]