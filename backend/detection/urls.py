from django.urls import path

from . import views

urlpatterns = [
    path("models/", views.ModelsView.as_view()),
    path("stream/start/", views.StreamStartView.as_view()),
    path("stream/stop/", views.StreamStopView.as_view()),
    path("statistics/", views.StatisticsView.as_view()),
    path("screenshot/", views.ScreenshotView.as_view()),
    path("screenshots/", views.ScreenshotListView.as_view()),
]
