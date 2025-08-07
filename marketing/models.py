from django.db import models

class MarketingMaterial(models.Model):
    MATERIAL_TYPES = [
        ('video', 'Video'),
        ('picture', 'Picture'),
    ]

    title = models.CharField(max_length=255)
    material_type = models.CharField(max_length=10, choices=MATERIAL_TYPES)
    file = models.FileField(upload_to='marketing_materials/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.material_type})"
