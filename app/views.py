from django.shortcuts import render, get_object_or_404
from app.models.Ticker import Ticker
from app.models.Prediction import Prediction

def index(request):
    tickers = Ticker.objects.all().order_by("-created_at")
    return render(request, "market/index.html", {"tickers": tickers})

def ticker_detail(request, pk):
    t = get_object_or_404(Ticker, pk=pk)
    if t.is_training:
        return render(request, "market/ticker_training.html", {"ticker": t})

    preds = {}
    for tf in ["1h", "1d", "1M"]:
        preds[tf] = Prediction.objects.filter(ticker=t, timeframe=tf).order_by("-predicted_at").first()

    models_meta = {m.timeframe: m for m in t.models.all()}
    return render(request, "market/ticker_detail.html", {"ticker": t, "preds": preds, "models": models_meta})
