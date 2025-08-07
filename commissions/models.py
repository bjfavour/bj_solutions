from django.db import models
from django.contrib.auth import get_user_model
from products.models import Product

User = get_user_model()  # ✅ This fetches your custom user model (with phone, etc.)

class SaleRecord(models.Model):
    affiliate = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sales')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)  # Total sale amount
    commission = models.DecimalField(max_digits=10, decimal_places=2)  # Commission earned
    date_sold = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.affiliate.username} sold {self.product.name} for ₦{self.amount}"

class Commission(models.Model):
    affiliate = models.ForeignKey(User, on_delete=models.CASCADE, related_name='commissions')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    amount_earned = models.DecimalField(max_digits=10, decimal_places=2)
    sale_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.affiliate.username} - ₦{self.amount_earned}"
