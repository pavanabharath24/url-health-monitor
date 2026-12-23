from dataclasses import dataclass
from typing import Iterable
from urllib.parse import urlparse


@dataclass
class CheckResult:
    url: str
    status_code: int
    latency_ms: float

    @property
    def is_healthy(self) -> bool:
        return 200 <= self.status_code < 400


def validate_url(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def classify_status(status_code: int) -> str:
    if 200 <= status_code < 300:
        return "healthy"
    if 300 <= status_code < 500:
        return "degraded"
    return "down"


def calculate_uptime(results: Iterable[CheckResult]) -> float:
    items = list(results)
    if not items:
        return 0.0
    healthy_count = sum(1 for r in items if r.is_healthy)
    return round((healthy_count / len(items)) * 100.0, 2)
