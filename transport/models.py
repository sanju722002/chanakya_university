from django.db import models

class Route(models.Model):
    name = models.CharField(max_length=100)

class Bus(models.Model):
    number = models.CharField(max_length=20)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    seats = models.IntegerField()