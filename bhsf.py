from __future__ import annotations
from dataclasses import dataclass, field
from collections import defaultdict
from typing import Any, Iterable

# Simple block
def simple_block(message: str) -> str:
    return f"Hello, {message.strip()}!"


# Complex block
@dataclass
class EventAggregator:
    threshold: int = 2
    buckets: dict[str, list[dict[str, Any]]] = field(default_factory=lambda: defaultdict(list))

    def add_event(self, event_type: str, payload: dict[str, Any]) -> None:
        if not event_type or not isinstance(payload, dict):
            raise ValueError("Invalid event data")
        self.buckets[event_type].append(payload)

    def summarize(self) -> dict[str, dict[str, Any]]:
        summary: dict[str, dict[str, Any]] = {}
        for event_type, events in self.buckets.items():
            summary[event_type] = {
                "count": len(events),
                "meets_threshold": len(events) >= self.threshold,
                "last_event": events[-1] if events else None,
            }
        return summary

    def merge(self, events: Iterable[tuple[str, dict[str, Any]]]) -> None:
        for event_type, payload in events:
            self.add_event(event_type, payload)


if __name__ == "__main__":
    print(simple_block("world"))

    aggregator = EventAggregator(threshold=2)
    aggregator.add_event("login", {"user": "alice"})
    aggregator.add_event("login", {"user": "bob"})
    aggregator.add_event("logout", {"user": "alice"})

    print(aggregator.summarize())