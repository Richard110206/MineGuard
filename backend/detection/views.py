import logging
import uuid

from django.core.files.base import ContentFile
from django.utils import timezone
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Screenshot
from .serializers import ScreenshotSerializer, StreamStartSerializer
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
        return Response(stats_service.get_snapshot())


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
