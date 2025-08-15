from django.db import models
from django.utils import timezone
from app.models.Ticker import Ticker
from app.enums import TimeframeEnum
from django.db.models import Manager

class ModelMeta(models.Model):
    objects: Manager["ModelMeta"]
    ticker: 'Ticker' = models.ForeignKey("Ticker", on_delete=models.CASCADE, related_name="models")
    timeframe = models.CharField(
        max_length=4,
        choices=TimeframeEnum.TimeframeEnum.to_array()
    )
    path = models.CharField(max_length=512)
    version = models.IntegerField(default=1)
    accuracy = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("ticker", "timeframe")

    def __str__(self):
        return f"{self.ticker.ticker} - {self.timeframe} v{self.version}"