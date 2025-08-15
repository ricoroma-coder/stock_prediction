from django.contrib import admin
from app.models import Ticker, ModelMeta, Prediction

@admin.register(Ticker)
class TickerAdmin(admin.ModelAdmin):
    list_display = ("ticker", "name", "type", "created_at", "is_training", "trained_at")
    readonly_fields = ("created_at", "trained_at", "is_training")
    ordering = ("-created_at",)
    search_fields = ("ticker", "name")

@admin.register(ModelMeta)
class ModelMetaAdmin(admin.ModelAdmin):
    list_display = ("ticker", "timeframe", "version", "accuracy", "created_at")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ("ticker", "timeframe", "predicted_at", "pred_direction", "pred_prob", "type", "result", "checked_at")
    readonly_fields = ("created_at",)
    ordering = ("-predicted_at",)
    list_filter = ("type", "timeframe")
