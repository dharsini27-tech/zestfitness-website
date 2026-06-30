from django.db import models

class membership(models.Model):
    fullname=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    membership_plan=models.CharField(max_length=50)
    join_date=models.DateField()

    def __str__(self):
        return self.fullname
