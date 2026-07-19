from rest_framework import serializers

from .models import Screenshot


class StreamStartSerializer(serializers.Serializer):
    source = serializers.CharField(
        help_text='RTSP URL or camera index (e.g., "0")'
    )
    model_name = serializers.CharField(
        default="yolo11n",
        help_text="Model name (e.g. yolo11n) or custom model filename without .pt",
    )
    confidence = serializers.FloatField(
        min_value=0.01, max_value=1.0, default=0.25
    )
    fps_target = serializers.IntegerField(
        min_value=1, max_value=60, default=15
    )


class ScreenshotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Screenshot
        fields = ["id", "image", "created_at", "detections"]
