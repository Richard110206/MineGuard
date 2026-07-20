from django.urls import path

from . import views

urlpatterns = [
    # Models
    path("models/", views.ModelsView.as_view()),
    # Stream
    path("stream/start/", views.StreamStartView.as_view()),
    path("stream/stop/", views.StreamStopView.as_view()),
    # Statistics & Safety
    path("statistics/", views.StatisticsView.as_view()),
    path("person-limit/", views.PersonLimitView.as_view()),
    # Screenshots
    path("screenshot/", views.ScreenshotView.as_view()),
    path("screenshots/", views.ScreenshotListView.as_view()),
    # Image Detection & Analysis
    path("detect/image/", views.ImageDetectView.as_view()),
    path("analyze/image/", views.ImageAnalyzeView.as_view()),
    # Alerts
    path("alerts/", views.AlertListView.as_view()),
    path("alerts/<int:pk>/resolve/", views.AlertResolveView.as_view()),
]
