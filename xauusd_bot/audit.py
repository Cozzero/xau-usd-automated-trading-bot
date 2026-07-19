"""Append-only structured audit records for reproducible analysis."""

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


class JsonlAuditLog:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def write(self, event: str, **details: Any) -> None:
        record = {"timestamp": datetime.now(UTC).isoformat(), "event": event, **details}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, sort_keys=True, default=str) + "\n")
