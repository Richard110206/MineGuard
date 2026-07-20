import logging
import threading
import time
from datetime import datetime, timezone

from django.core.files.base import ContentFile
from django.utils import timezone as django_timezone

logger = logging.getLogger(__name__)

DEFAULT_PERSON_LIMIT = 10
ALERT_COOLDOWN = 10  # seconds between same-type alerts


class SafetyService:
    """Evaluates safety rules against detection results.

    Currently supports:
    - Person count monitoring (over-limit alerts)
    - Safety score calculation
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._person_limit: int = DEFAULT_PERSON_LIMIT
        self._total_alerts: int = 0
        self._max_person_count: int = 0
        self._last_alert_time: dict[str, float] = {}

    @property
    def person_limit(self) -> int:
        return self._person_limit

    @person_limit.setter
    def person_limit(self, value: int) -> None:
        self._person_limit = max(1, value)

    def evaluate(
        self, detections: list[dict], frame_jpeg: bytes | None = None
    ) -> tuple[list[dict], int]:
        """Evaluate safety rules against detections.

        Args:
            detections: List of detection dicts from YOLO.
            frame_jpeg: Optional JPEG bytes for alert snapshots.

        Returns:
            (violations, safety_score)
        """
        with self._lock:
            violations = []
            now = time.time()

            # Count persons
            person_count = sum(
                1 for d in detections if d["class"].lower() == "person"
            )
            if person_count > self._max_person_count:
                self._max_person_count = person_count

            # Rule: Person over-limit
            if person_count > self._person_limit:
                last_time = self._last_alert_time.get("person_over_limit", 0)
                if now - last_time >= ALERT_COOLDOWN:
                    self._last_alert_time["person_over_limit"] = now
                    self._total_alerts += 1
                    violations.append({
                        "type": "person_over_limit",
                        "severity": "critical",
                        "message": (
                            f"人员超限告警：当前 {person_count} 人，"
                            f"超过上限 {self._person_limit} 人"
                        ),
                        "class_name": "person",
                        "confidence": 1.0,
                        "person_count": person_count,
                    })

            # Calculate safety score
            score = self._calculate_score(person_count, len(violations) > 0)

            return violations, score

    def _calculate_score(
        self, person_count: int, has_violation: bool
    ) -> int:
        """Calculate safety score (0-100).

        Factors:
        - Base score: 100
        - Deduction for high person count
        - Deduction for active violations
        """
        score = 100

        # Deduction for approaching or exceeding person limit
        if person_count > self._person_limit:
            score -= 30
        elif person_count > self._person_limit * 0.8:
            score -= 10

        # Deduction for violations
        if has_violation:
            score -= 20

        return max(0, min(100, score))

    def get_stats(self) -> dict:
        with self._lock:
            return {
                "total_alerts": self._total_alerts,
                "max_person_count": self._max_person_count,
                "person_limit": self._person_limit,
            }

    def reset(self) -> None:
        with self._lock:
            self._total_alerts = 0
            self._max_person_count = 0
            self._last_alert_time.clear()


safety_service = SafetyService()
