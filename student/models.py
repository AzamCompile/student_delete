from django.db import models

# Create your models here.


class Student(models.Model):
    name=models.CharField(max_length=300)
    age=models.IntegerField()
    email=models.EmailField()
    course=models.CharField(max_length=200)
    create_ad=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name