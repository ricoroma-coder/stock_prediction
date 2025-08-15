from django.db.models.signals import post_save
from django.dispatch import receiver
from app.models.Ticker import Ticker
from tasks import start_training_for_ticker

@receiver(post_save, sender=Ticker)
def trigger_training(sender, instance, created, **kwargs):
    if created:
        instance.is_training = True
        instance.save(update_fields=["is_training"])
        start_training_for_ticker.delay(instance.id)
