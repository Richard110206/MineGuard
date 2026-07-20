import logging
import threading
from pathlib import Path
from typing import Optional

import numpy as np

logger = logging.getLogger(__name__)

MODELS_DIR = Path(__file__).resolve().parents[3] / "models"


class YOLOService:
    """Manages YOLO model loading and inference with thread-safe caching.

    Usage:
        service = yolo_service  # module-level singleton
        annotated, detections = service.detect(frame, model_name="best")
    """

    def __init__(self) -> None:
        self._models: dict[str, object] = {}
        self._lock = threading.Lock()

    def _resolve_model_path(self, model_name: str) -> str:
        """Check custom models/ first, then fall back to ultralytics auto-download."""
        custom_path = MODELS_DIR / f"{model_name}.pt"
        if custom_path.exists():
            logger.info("Loading custom model: %s", custom_path)
            return str(custom_path)
        logger.info("Model '%s' not in models/, will auto-download", model_name)
        return f"{model_name}.pt"

    def get_model(self, model_name: str = "yolo11n") -> object:
        with self._lock:
            if model_name not in self._models:
                from ultralytics import YOLO

                path = self._resolve_model_path(model_name)
                self._models[model_name] = YOLO(path)
            return self._models[model_name]

    def detect(
        self,
        frame: np.ndarray,
        model_name: str = "yolo11n",
        confidence: float = 0.25,
    ) -> tuple[np.ndarray, list[dict]]:
        """Run detection on a single BGR frame.

        Returns:
            (annotated_frame, detections_list)
        """
        model = self.get_model(model_name)
        results = model(frame, conf=confidence, verbose=False)

        annotated_frame = results[0].plot()
        detections = [
            {
                "class": results[0].names[int(box.cls)],
                "confidence": round(float(box.conf), 3),
                "bbox": [round(x, 1) for x in box.xyxy.tolist()[0]],
            }
            for box in results[0].boxes
        ]

        return annotated_frame, detections

    def detect_raw(
        self,
        frame: np.ndarray,
        model_name: str = "yolo11n",
        confidence: float = 0.25,
    ) -> tuple[np.ndarray, list[dict]]:
        """Run detection without annotation — returns raw frame + detections.

        Returns:
            (raw_frame, detections_list)
        """
        model = self.get_model(model_name)
        results = model(frame, conf=confidence, verbose=False)

        detections = [
            {
                "class": results[0].names[int(box.cls)],
                "confidence": round(float(box.conf), 3),
                "bbox": [round(x, 1) for x in box.xyxy.tolist()[0]],
            }
            for box in results[0].boxes
        ]

        return frame, detections

    def available_models(self) -> list[str]:
        """Predefined models + any .pt files found in models/ directory."""
        models = ["yolo11n", "yolo11s", "yolo11m", "yolo11l", "yolo11x"]
        if MODELS_DIR.exists():
            for pt_file in MODELS_DIR.glob("*.pt"):
                if pt_file.stem not in models:
                    models.append(pt_file.stem)
        return models


# Module-level singleton — Python only executes this once on first import.
yolo_service = YOLOService()
