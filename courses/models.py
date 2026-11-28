from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)


class Course(models.Model):   
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)


class Faculty(models.Model):
    name = models.CharField(max_length=100)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)  


class StudentInquiry(models.Model):
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)   
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    consent = models.BooleanField()