import logging
import threading
import time
from collections import Counter

logger = logging.getLogger(__name__)


class StatisticsService:
    """Thread-safe accumulator for detection statistics."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._class_counts: Counter = Counter()
        self._total_frames: int = 0
        self._total_objects: int = 0
        self._start_time: float | None = None
        self._per_frame_sum: int = 0
        self._per_frame_count: int = 0
        # Confidence bins: map 0.1, 0.2, ..., 1.0 -> count
        self._conf_bins: Counter = Counter()
        # Safety
        self._person_count: int = 0
        self._safety_score: int = 100
        self._violation_counts: Counter = Counter()

    def reset(self) -> None:
        with self._lock:
            self._class_counts.clear()
            self._total_frames = 0
            self._total_objects = 0
            self._start_time = time.time()
            self._per_frame_sum = 0
            self._per_frame_count = 0
            self._conf_bins.clear()
            self._person_count = 0
            self._safety_score = 100
            self._violation_counts.clear()

    def update(self, detections: list[dict]) -> None:
        with self._lock:
            self._total_frames += 1
            n = len(detections)
            self._total_objects += n
            self._per_frame_sum += n
            self._per_frame_count += 1

            for det in detections:
                self._class_counts[det["class"]] += 1
                self._conf_bins[round(det["confidence"], 1)] += 1

    def get_snapshot(self) -> dict:
        with self._lock:
            elapsed = time.time() - self._start_time if self._start_time else 0
            avg = (
                self._per_frame_sum / self._per_frame_count
                if self._per_frame_count
                else 0
            )
            return {
                "total_frames": self._total_frames,
                "total_objects": self._total_objects,
                "elapsed_seconds": round(elapsed, 1),
                "avg_objects_per_frame": round(avg, 2),
                "class_counts": dict(self._class_counts),
                "confidence_distribution": dict(sorted(self._conf_bins.items())),
                "fps": round(self._total_frames / elapsed, 2) if elapsed > 0 else 0,
                "person_count": self._person_count,
                "safety_score": self._safety_score,
                "violation_counts": dict(self._violation_counts),
            }

    def update_safety(self, person_count: int, safety_score: int) -> None:
        with self._lock:
            self._person_count = person_count
            self._safety_score = safety_score

    def record_violation(self, violation_type: str) -> None:
        with self._lock:
            self._violation_counts[violation_type] += 1


# Module-level singleton
stats_service = StatisticsService()
