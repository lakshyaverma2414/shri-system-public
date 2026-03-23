"""In-memory stream abstraction used by the public SHRI demo.

The private SHRI deployment uses a queue or stream transport layer to move
messages between ingestion, analytics, and decision components. This module is
an intentionally simple stand-in that demonstrates the pattern without opening
any real Redis connections.
"""

from __future__ import annotations

from collections import defaultdict, deque
from copy import deepcopy
from threading import Lock
from typing import Any, Deque, Dict, Optional


class MockRedisStream:
    """A lightweight, offline replacement for Redis stream semantics."""

    def __init__(self) -> None:
        self._topics: Dict[str, Deque[Dict[str, Any]]] = defaultdict(deque)
        self._lock = Lock()

    def publish(self, topic: str, payload: Dict[str, Any]) -> int:
        """Append a message to a topic and return the new topic size."""

        with self._lock:
            message = deepcopy(dict(payload))
            self._topics[topic].append(message)
            return len(self._topics[topic])

    def latest(self, topic: str) -> Optional[Dict[str, Any]]:
        """Return the latest message for a topic without consuming it."""

        with self._lock:
            if not self._topics[topic]:
                return None
            return deepcopy(self._topics[topic][-1])

    def consume(self, topic: str) -> Optional[Dict[str, Any]]:
        """Pop the oldest message from a topic, if one exists."""

        with self._lock:
            if not self._topics[topic]:
                return None
            return deepcopy(self._topics[topic].popleft())

    def size(self, topic: str) -> int:
        """Return the current number of queued messages for a topic."""

        with self._lock:
            return len(self._topics[topic])
