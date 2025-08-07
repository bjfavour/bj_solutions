from django.db import models

class ProductCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    COMMISSION_TYPE_CHOICES = [
        ('flat', 'Flat'),
        ('percent', 'Percent'),
    ]

    name = models.CharField(max_length=100)
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE, related_name='products')
    commission_type = models.CharField(max_length=10, choices=COMMISSION_TYPE_CHOICES)
    commission_value = models.DecimalField(max_digits=10, decimal_places=2)  # Naira or percentage

    def __str__(self):
        return f"{self.name} ({self.category.name})"
