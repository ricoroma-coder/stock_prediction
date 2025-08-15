from django.urls import path
import views

app_name = "market"

urlpatterns = [
    path("", views.index, name="index"),
    path("ticker/<int:pk>/", views.ticker_detail, name="ticker_detail"),
]
