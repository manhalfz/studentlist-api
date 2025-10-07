from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.IntegerField()
    branch = models.CharField(max_length=50, null=True, blank=True)
    year = models.IntegerField(default=1)
    gpa = models.FloatField(default=0.0)

    def __str__(self):
        return self.name
