from django.db import models
from django.utils import timezone
from app.models.Ticker import Ticker
from app.enums import TimeframeEnum
from django.db.models import Manager

class Prediction(models.Model):
    objects: Manager["Prediction"]
    TYPE_CHOICES = [("LEARNING", "LEARNING"), ("WORKING", "WORKING")]
    ticker: 'Ticker' = models.ForeignKey("Ticker", on_delete=models.CASCADE)
    timeframe = models.CharField(
        max_length=4,
        choices=TimeframeEnum.TimeframeEnum.to_array()
    )
    created_at = models.DateTimeField(default=timezone.now)
    predicted_at = models.DateTimeField()
    pred_direction = models.IntegerField()
    pred_prob = models.FloatField()
    price_target = models.FloatField(null=True, blank=True)
    type = models.CharField(max_length=16, choices=TYPE_CHOICES, default="WORKING")
    result = models.BooleanField(null=True, blank=True)
    checked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-predicted_at"]

    def __str__(self):
        return f"{self.ticker.ticker} {self.timeframe} Prediction at {self.predicted_at}"