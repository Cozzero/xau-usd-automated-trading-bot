import json
import tempfile
import unittest
from pathlib import Path

from xauusd_bot.audit import JsonlAuditLog


class AuditTests(unittest.TestCase):
    def test_writes_structured_append_only_record(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.jsonl"
            JsonlAuditLog(path).write("candles_validated", candles=4)
            record = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(record["event"], "candles_validated")
        self.assertEqual(record["candles"], 4)
        self.assertIn("timestamp", record)


if __name__ == "__main__":
    unittest.main()
