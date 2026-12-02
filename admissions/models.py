from django.db import models

# Create your models here.

class Admission(models.Model):
    student = models.CharField(max_length=100)
    f_name = models.CharField(max_length=100)
    age = models.IntegerField()
    st_class = models.CharField(max_length=100,unique=True)
    mobile_number = models.IntegerField()
    dob = models.DateField()
    email = models.EmailField()
    

    def __str__(self):
        return self.student

    class Meta():
        verbose_name = "Admission"
        verbose_name_plural = "Admissions"
