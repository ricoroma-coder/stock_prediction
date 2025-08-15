from django.db import models
from django.utils import timezone
from django.db.models import Manager

class Ticker(models.Model):
    objects: Manager["Ticker"]
    name = models.CharField(max_length=128)
    ticker = models.CharField(max_length=32, unique=True)
    TYPE_CHOICES = [("ACAO", "Ação"), ("FII", "FII")]
    type = models.CharField(max_length=8, choices=TYPE_CHOICES)
    created_at = models.DateTimeField(default=timezone.now)
    is_training = models.BooleanField(default=False)
    trained_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.ticker} - {self.name}"