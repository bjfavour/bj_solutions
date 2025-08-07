from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone = models.CharField(max_length=20, unique=True, null=True, blank=True)
    is_affiliate = models.BooleanField(default=True)
    
    # ✅ Add this field for profile picture upload
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    def __str__(self):
        return self.username


class BankDetail(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='bank_detail')
    bank_name = models.CharField(max_length=100)
    account_number = models.CharField(max_length=20)
    account_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username}'s bank details"



