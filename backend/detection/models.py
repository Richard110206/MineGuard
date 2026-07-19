from django.db import models


class Screenshot(models.Model):
    image = models.ImageField(upload_to="screenshots/")
    created_at = models.DateTimeField(auto_now_add=True)
    detections = models.JSONField(default=dict)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Screenshot {self.id} — {self.created_at:%Y-%m-%d %H:%M:%S}"
