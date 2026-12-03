from django.db import models
from django.conf import settings

class Student (models.Model, ):

    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE,null=True,blank=True)

    name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField()
    resume = models.FileField(upload_to='resumes/', blank=True)
    profile_photo = models.ImageField(upload_to='students/', blank=True)


    def __str__(self):
      return self.name

class Employee (models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    salary=models.IntegerField()
    email=models.EmailField()
    resume = models.FileField(upload_to='resumes/', blank=True)
    profile_photo = models.ImageField(upload_to='students/', blank=True)

    def __str__(self):
      return self.name
# Create your models here.
