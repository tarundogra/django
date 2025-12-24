
from django.db import models

class Student(models.Model):  
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    roll_number = models.CharField(max_length=20)
    classroom = models.CharField(max_length=50)
    image = models.ImageField(upload_to='students/', null=True, blank=True)

    def __str__(self):
        return self.name


class signin(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name