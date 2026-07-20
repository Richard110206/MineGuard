import base64
import logging
import uuid

from django.core.files.base import ContentFile
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Screenshot, SafetyAlert
from .serializers import (
    SafetyAlertSerializer,
    SafetyAlertResolveSerializer,
    ScreenshotSerializer,
    StreamStartSerializer,
    DetectionSessionSerializer,
)
from .services.llm_service import analyze_image
from .services.safety_service import safety_service
from .services.stream_service import stream_service
from .services.yolo_service import yolo_service

logger = logging.getLogger(__name__)


class ModelsView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({"models": yolo_service.available_models()})


class StreamStartView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = StreamStartSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        try:
            stream_service.start(
                source=data["source"],
                model_name=data["model_name"],
                confidence=data["confidence"],
                fps_target=data["fps_target"],
            )
            return Response({"status": "started"}, status=status.HTTP_200_OK)
        except RuntimeError as e:
            logger.warning("Stream start failed: %s", e)
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class StreamStopView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        stream_service.stop()
        return Response({"status": "stopped"})


class StatisticsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from .services.statistics_service import stats_service
        snapshot = stats_service.get_snapshot()
        snapshot.update(safety_service.get_stats())
        return Response(snapshot)


class PersonLimitView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({"person_limit": safety_service.person_limit})

    def put(self, request):
        limit = request.data.get("person_limit")
        if limit is None or not isinstance(limit, int) or limit < 1:
            return Response(
                {"error": "person_limit must be a positive integer"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        safety_service.person_limit = limit
        return Response({"person_limit": safety_service.person_limit})


class ScreenshotView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        jpeg_bytes = stream_service.get_current_frame()

        if jpeg_bytes is None:
            return Response(
                {"error": "No active stream frame available"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        from .services.statistics_service import stats_service
        stats = stats_service.get_snapshot()
        filename = f"screenshot_{uuid.uuid4().hex[:8]}_{timezone.now().strftime('%Y%m%d_%H%M%S')}.jpg"

        screenshot = Screenshot(detections=stats.get("class_counts", {}))
        screenshot.image.save(filename, ContentFile(jpeg_bytes), save=True)

        serializer = ScreenshotSerializer(screenshot)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ScreenshotListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        screenshots = Screenshot.objects.all()[:50]
        serializer = ScreenshotSerializer(screenshots, many=True)
        return Response(serializer.data)


class ImageDetectView(APIView):
    """Upload an image for YOLO detection (no stream required)."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        image_file = request.FILES.get("image")
        if not image_file:
            return Response(
                {"error": "No image file provided"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        import cv2
        import numpy as np

        # Read uploaded image
        file_bytes = image_file.read()
        nparr = np.frombuffer(file_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if frame is None:
            return Response(
                {"error": "Invalid image file"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Run YOLO detection
        model_name = request.data.get("model_name", "yolo11n")
        confidence = float(request.data.get("confidence", 0.25))

        try:
            annotated, detections = yolo_service.detect(
                frame, model_name, confidence
            )
        except Exception as e:
            return Response(
                {"error": f"Detection failed: {e}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        # Encode annotated frame as base64
        _, jpeg = cv2.imencode(".jpg", annotated, [cv2.IMWRITE_JPEG_QUALITY, 85])
        annotated_b64 = base64.b64encode(jpeg).decode("utf-8")

        # Count persons
        person_count = sum(
            1 for d in detections if d["class"].lower() == "person"
        )

        return Response({
            "annotated_image": annotated_b64,
            "detections": detections,
            "person_count": person_count,
            "total_detections": len(detections),
        })


class ImageAnalyzeView(APIView):
    """Upload image for YOLO + GLM-4V multimodal analysis."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        image_file = request.FILES.get("image")
        if not image_file:
            return Response(
                {"error": "No image file provided"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        import cv2
        import numpy as np

        file_bytes = image_file.read()
        nparr = np.frombuffer(file_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if frame is None:
            return Response(
                {"error": "Invalid image file"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Step 1: YOLO detection
        model_name = request.data.get("model_name", "yolo11n")
        confidence = float(request.data.get("confidence", 0.25))

        try:
            annotated, detections = yolo_service.detect(
                frame, model_name, confidence
            )
        except Exception as e:
            return Response(
                {"error": f"Detection failed: {e}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        # Encode annotated image
        _, jpeg = cv2.imencode(".jpg", annotated, [cv2.IMWRITE_JPEG_QUALITY, 85])
        annotated_b64 = base64.b64encode(jpeg).decode("utf-8")

        # Step 2: Build detection text for LLM
        detection_lines = []
        class_counts = {}
        for det in detections:
            cls = det["class"]
            class_counts[cls] = class_counts.get(cls, 0) + 1
        for cls, count in class_counts.items():
            confs = [d["confidence"] for d in detections if d["class"] == cls]
            detection_lines.append(f"- {cls}: {count}个 (置信度: {confs})")
        detection_text = "\n".join(detection_lines) if detection_lines else "未检测到目标"

        # Step 3: Call GLM-4V (sync wrapper)
        import asyncio
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
        analysis = loop.run_until_complete(analyze_image(file_bytes, detection_text))

        return Response({
            "annotated_image": annotated_b64,
            "detections": detections,
            "person_count": sum(1 for d in detections if d["class"].lower() == "person"),
            "total_detections": len(detections),
            "analysis": analysis,
        })


class AlertListView(generics.ListAPIView):
    """List safety alerts with optional filtering."""
    permission_classes = [IsAuthenticated]
    serializer_class = SafetyAlertSerializer
    queryset = SafetyAlert.objects.all()

    def get_queryset(self):
        qs = super().get_queryset()
        alert_type = self.request.query_params.get("type")
        severity = self.request.query_params.get("severity")
        resolved = self.request.query_params.get("resolved")
        if alert_type:
            qs = qs.filter(alert_type=alert_type)
        if severity:
            qs = qs.filter(severity=severity)
        if resolved is not None:
            qs = qs.filter(resolved=resolved.lower() == "true")
        return qs[:100]


class AlertResolveView(APIView):
    """Mark an alert as resolved."""
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            alert = SafetyAlert.objects.get(pk=pk)
        except SafetyAlert.DoesNotExist:
            return Response(
                {"error": "Alert not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        alert.resolved = True
        alert.save(update_fields=["resolved"])
        serializer = SafetyAlertSerializer(alert)
        return Response(serializer.data)
