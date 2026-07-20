import base64
import logging
import threading
import time
import uuid
from datetime import timezone
from typing import Optional

import cv2

from .safety_service import safety_service
from .statistics_service import stats_service
from .yolo_service import yolo_service

logger = logging.getLogger(__name__)

MAX_INFER_WIDTH = 640
MAX_INFER_HEIGHT = 480
JPEG_QUALITY = 60
STATS_INTERVAL = 10


class StreamService:
    """Manages a single active video stream with YOLO detection."""

    def __init__(self) -> None:
        self._running: bool = False
        self._lock = threading.Lock()
        self._thread: Optional[threading.Thread] = None
        self._cap: Optional[cv2.VideoCapture] = None
        self._current_frame_jpeg: Optional[bytes] = None
        self._source: str = "0"
        self._model_name: str = "yolo11n"
        self._confidence: float = 0.25
        self._fps_target: int = 15
        self._frame_count: int = 0

    @property
    def is_running(self) -> bool:
        return self._running

    def start(
        self,
        source: str,
        model_name: str = "yolo11n",
        confidence: float = 0.25,
        fps_target: int = 15,
    ) -> None:
        with self._lock:
            if self._running:
                raise RuntimeError("Stream is already running")

            self._source = source
            self._model_name = model_name
            self._confidence = confidence
            self._fps_target = fps_target

            cap_source = int(source) if source.isdigit() else source
            self._cap = cv2.VideoCapture(cap_source)
            if not self._cap.isOpened():
                raise RuntimeError(f"Cannot open video source: {source}")

            self._cap.set(cv2.CAP_PROP_FRAME_WIDTH, MAX_INFER_WIDTH)
            self._cap.set(cv2.CAP_PROP_FRAME_HEIGHT, MAX_INFER_HEIGHT)
            self._cap.set(cv2.CAP_PROP_FPS, min(fps_target, 30))
            self._cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))

            stats_service.reset()
            safety_service.reset()
            self._running = True
            self._frame_count = 0
            self._thread = threading.Thread(target=self._capture_loop, daemon=True)
            self._thread.start()
            logger.info("Stream started: source=%s, model=%s", source, model_name)

    def stop(self) -> None:
        if not self._running:
            return
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        if self._cap:
            self._cap.release()
            self._cap = None
        logger.info("Stream stopped")

    def get_current_frame(self) -> Optional[bytes]:
        return self._current_frame_jpeg

    def _resize_for_inference(self, frame: cv2.typing.MatLike) -> cv2.typing.MatLike:
        h, w = frame.shape[:2]
        if w > MAX_INFER_WIDTH or h > MAX_INFER_HEIGHT:
            scale = min(MAX_INFER_WIDTH / w, MAX_INFER_HEIGHT / h)
            return cv2.resize(
                frame, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_LINEAR
            )
        return frame

    def _reconnect(self) -> None:
        if self._cap:
            self._cap.release()
        time.sleep(1)
        cap_source = int(self._source) if self._source.isdigit() else self._source
        self._cap = cv2.VideoCapture(cap_source)
        self._cap.set(cv2.CAP_PROP_FRAME_WIDTH, MAX_INFER_WIDTH)
        self._cap.set(cv2.CAP_PROP_FRAME_HEIGHT, MAX_INFER_HEIGHT)
        logger.warning("Reconnecting to source: %s", self._source)

    def _capture_loop(self) -> None:
        frame_interval = 1.0 / self._fps_target
        consecutive_failures = 0

        while self._running:
            loop_start = time.time()

            # Drain buffered frames — only keep the latest
            ret, frame = False, None
            for _ in range(3):
                r, f = self._cap.read()
                if r:
                    ret, frame = True, f

            if not ret:
                consecutive_failures += 1
                if consecutive_failures > 30:
                    self._reconnect()
                    consecutive_failures = 0
                else:
                    time.sleep(0.03)
                continue

            consecutive_failures = 0
            self._frame_count += 1

            infer_frame = self._resize_for_inference(frame)

            try:
                raw_frame, detections = yolo_service.detect_raw(
                    infer_frame, self._model_name, self._confidence
                )
            except RuntimeError as e:
                logger.error("Detection runtime error: %s", e)
                continue
            except ValueError as e:
                logger.error("Detection value error: %s", e)
                continue

            stats_service.update(detections)

            # Evaluate safety rules
            violations, safety_score = safety_service.evaluate(detections)
            person_count = sum(
                1 for d in detections if d["class"].lower() == "person"
            )
            stats_service.update_safety(person_count, safety_score)

            for v in violations:
                stats_service.record_violation(v["type"])

            # Save annotated frame for screenshots (use original detect with boxes)
            try:
                _, _ = yolo_service.detect(
                    infer_frame, self._model_name, self._confidence
                )
            except Exception:
                pass

            # Encode raw frame (no boxes) for frontend rendering
            _, jpeg = cv2.imencode(
                ".jpg", raw_frame, [cv2.IMWRITE_JPEG_QUALITY, JPEG_QUALITY]
            )
            jpeg_bytes = jpeg.tobytes()
            self._current_frame_jpeg = jpeg_bytes

            include_stats = self._frame_count % STATS_INTERVAL == 1
            self._broadcast_frame(
                jpeg_bytes, detections, violations, safety_score, include_stats
            )

            elapsed = time.time() - loop_start
            sleep_time = frame_interval - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)

    def _broadcast_frame(
        self,
        jpeg_bytes: bytes,
        detections: list[dict],
        violations: list[dict],
        safety_score: int,
        include_stats: bool = False,
    ) -> None:
        try:
            from asgiref.sync import async_to_sync
            from channels.layers import get_channel_layer

            channel_layer = get_channel_layer()
            if channel_layer is None:
                return

            frame_b64 = base64.b64encode(jpeg_bytes).decode("utf-8")
            message: dict = {
                "type": "stream_frame",
                "frame": frame_b64,
                "detections": detections,
                "safety_score": safety_score,
            }
            if violations:
                message["alerts"] = violations
            if include_stats:
                message["stats"] = stats_service.get_snapshot()

            async_to_sync(channel_layer.group_send)("stream", message)
        except ConnectionError as e:
            logger.warning("Broadcast connection error: %s", e)
        except OSError as e:
            logger.warning("Broadcast OS error: %s", e)


# Module-level singleton
stream_service = StreamService()
