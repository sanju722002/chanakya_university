from django.db import models
from courses.models import Course

class Hostel(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    room_type = models.CharField(max_length=50)
    total_rooms = models.IntegerField()