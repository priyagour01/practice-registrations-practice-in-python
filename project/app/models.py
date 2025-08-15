from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    document = models.FileField(upload_to='file/')
    passw= models.CharField(max_length=50)
    c_passw =models.CharField(max_length=50)


class Query(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    Query=models.TextField()

    def __str__(self):
        return self.name
        # self.name = name
        # self.email = email
        # self.passw = passw
        # self.c_passw = c_passw
