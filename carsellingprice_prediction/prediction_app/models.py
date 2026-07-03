from django.db import models

class Prediction(models.Model):
    km_driven = models.FloatField()
    selling_price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return f"{self.km_driven} -> {self.selling_price}"
