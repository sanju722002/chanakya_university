from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register),
    path('courses/', courses_list),
    path('faculty/<int:id>/', faculty_by_course),
]