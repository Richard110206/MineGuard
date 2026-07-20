from rest_framework import serializers

from .models import Screenshot, SafetyAlert, DetectionSession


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


class SafetyAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = SafetyAlert
        fields = [
            "id", "timestamp", "alert_type", "severity",
            "message", "class_name", "confidence",
            "bbox", "snapshot", "resolved",
        ]
        read_only_fields = fields


class SafetyAlertResolveSerializer(serializers.Serializer):
    resolved = serializers.BooleanField(default=True)


class DetectionSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetectionSession
        fields = [
            "id", "started_at", "ended_at", "model_name",
            "source", "confidence", "fps_target",
            "total_frames", "total_alerts", "max_person_count",
        ]
        read_only_fields = fields
