from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
# Create your models here.

class CustomUser(AbstractUser):
    # Add extra fields here if you want
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    company_name = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.username
    
class Bank(models.Model):
    branch = models.CharField(max_length=150)
    mfo = models.CharField(max_length=20, unique=True)  # Bank code
    address = models.CharField(max_length=255, blank=True, null=True)
    
    def __str__(self):
        return self.branch


class Clients(models.Model):
    full_name = models.CharField(max_length=20, blank=True, null=True)
    phone_number = models.CharField(max_length=100, blank=True, null=True)
    bank_account = models.CharField(unique=True, max_length=20, blank=True, null=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name="clients"
    )
    bank = models.ForeignKey(Bank, on_delete=models.CASCADE )

    def __str__(self):
        return f'{self.full_name} | {self.bank}'

