from django.db import models


class Screenshot(models.Model):
    image = models.ImageField(upload_to="screenshots/")
    created_at = models.DateTimeField(auto_now_add=True)
    detections = models.JSONField(default=dict)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Screenshot {self.id} — {self.created_at:%Y-%m-%d %H:%M:%S}"


class SafetyAlert(models.Model):
    SEVERITY_CHOICES = [
        ("warning", "Warning"),
        ("critical", "Critical"),
    ]

    timestamp = models.DateTimeField(auto_now_add=True)
    alert_type = models.CharField(max_length=100)
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES, default="warning")
    message = models.TextField(default="")
    class_name = models.CharField(max_length=50, default="")
    confidence = models.FloatField(default=0.0)
    bbox = models.JSONField(default=list)
    snapshot = models.ImageField(upload_to="alerts/", blank=True, null=True)
    resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ["-timestamp"]

    def __str__(self):
        return f"Alert {self.id} — {self.alert_type} — {self.timestamp:%H:%M:%S}"


class DetectionSession(models.Model):
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(blank=True, null=True)
    model_name = models.CharField(max_length=50, default="")
    source = models.CharField(max_length=200, default="")
    confidence = models.FloatField(default=0.25)
    fps_target = models.IntegerField(default=15)
    total_frames = models.IntegerField(default=0)
    total_alerts = models.IntegerField(default=0)
    max_person_count = models.IntegerField(default=0)

    class Meta:
        ordering = ["-started_at"]

    def __str__(self):
        return f"Session {self.id} — {self.model_name} — {self.started_at:%Y-%m-%d %H:%M:%S}"
