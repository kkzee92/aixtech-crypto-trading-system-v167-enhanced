"""Zero-trust security utilities for paper-only system (enhanced v167)."""
import hashlib
import hmac
import json
import re
from datetime import datetime
from typing import Any, Dict, List, Optional
import time

class RateLimiter:
    def __init__(self, capacity: int = 30, refill_rate: float = 0.7, burst: int = 10):
        self.capacity = capacity
        self.tokens = capacity
        self.refill_rate = refill_rate
        self.burst = burst
        self.last_refill = time.time()

    def allow(self) -> bool:
        now = time.time()
        self.tokens = min(self.capacity + self.burst, self.tokens + (now - self.last_refill) * self.refill_rate)
        self.last_refill = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

def redact_secrets(text: str) -> str:
    patterns = [
        r'(sk-[a-zA-Z0-9_-]{20,})',
        r'(xai-[a-zA-Z0-9_-]{20,})',
        r'(api[_-]?key[=:]\s*["\']?)([a-zA-Z0-9_-]{10,})',
        r'(secret[=:]\s*["\']?)([a-zA-Z0-9_-]{8,})',
        r'(private[_-]?key[=:]\s*["\']?)([a-zA-Z0-9_-]{20,})',
        r'(0x[a-fA-F0-9]{40,})',
        r'(mnemonic|seed phrase|recovery phrase)[=:]\s*[\w\s]{20,}',
        r'(token[=:]\s*["\']?)([a-zA-Z0-9_-]{15,})',
        r'(password[=:]\s*["\']?)([^"\'\s]{6,})',
        r'(bearer\s+)([a-zA-Z0-9_.-]{20,})',
    ]
    result = text
    for pat in patterns:
        result = re.sub(pat, r'\1***REDACTED***', result, flags=re.IGNORECASE)
    return result

def validate_input(data: Any) -> bool:
    """Basic input validation stub for market data."""
    if isinstance(data, dict):
        required = {"close", "high", "low", "volume"}
        if not required.issubset(data.keys()):
            return False
        for k in required:
            if not isinstance(data[k], (int, float)) or data[k] < 0:
                return False
    return True

class AuditLog:
    def __init__(self, hmac_key: Optional[bytes] = None):
        self.entries: List[Dict[str, Any]] = []
        self.hmac_key = hmac_key or b"demo-research-key-v167-enhanced"

    def log(self, event: Dict[str, Any]) -> str:
        entry = {
            "ts": datetime.utcnow().isoformat() + "Z",
            "event": event,
            "prev_hash": self._last_hash() or "genesis"
        }
        payload = json.dumps(entry, sort_keys=True, default=str).encode()
        entry["hash"] = hashlib.sha256(payload).hexdigest()
        entry["hmac"] = hmac.new(self.hmac_key, payload, hashlib.sha256).hexdigest()
        self.entries.append(entry)
        return entry["hash"]

    def _last_hash(self) -> Optional[str]:
        return self.entries[-1]["hash"] if self.entries else None

    def merkle_root(self) -> str:
        if not self.entries:
            return "empty"
        hashes = [e["hash"] for e in self.entries]
        while len(hashes) > 1:
            if len(hashes) % 2 == 1:
                hashes.append(hashes[-1])
            hashes = [hashlib.sha256((hashes[i] + hashes[i+1]).encode()).hexdigest()
                      for i in range(0, len(hashes), 2)]
        return hashes[0]

class CircuitBreaker:
    def __init__(self, failure_threshold: int = 5, recovery_timeout: float = 60.0):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failures = 0
        self.last_failure = 0.0
        self.state = "closed"

    def record_failure(self):
        self.failures += 1
        self.last_failure = time.time()
        if self.failures >= self.failure_threshold:
            self.state = "open"

    def allow(self) -> bool:
        if self.state == "open":
            if time.time() - self.last_failure > self.recovery_timeout:
                self.state = "half-open"
                return True
            return False
        return True

def rotate_key_stub(current_key: bytes) -> bytes:
    return hashlib.sha256(current_key + b"-rotated-v167-enhanced").digest()
