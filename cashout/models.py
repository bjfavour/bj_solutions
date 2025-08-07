from django.db import models
from django.conf import settings

class CashoutRequest(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    requested_amount = models.DecimalField(max_digits=10, decimal_places=2)
    fee = models.DecimalField(max_digits=10, decimal_places=2, default=1000.00)
    approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def final_amount(self):
        return self.requested_amount - self.fee

    def __str__(self):
        return f"{self.user.username} - {self.final_amount} (after ₦1,000 fee)"


