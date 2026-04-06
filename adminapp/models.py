from django.db import models

# Create your models here.
class useraccount(models.Model):
    ROLE_CHOICES = [
    ('employer','Employer'),
    ('jobseeker','Job Seeker'),
]
    firstname=models.CharField(max_length=50)
    lastname=models.CharField(max_length=50)
    email=models.EmailField(primary_key=True)
    Phonenumber=models.IntegerField(max_length=20)
    role=models.CharField(max_length=10, choices=ROLE_CHOICES)
    password = models.CharField(max_length=150)
    def __str__(self):
        return self.firstname
