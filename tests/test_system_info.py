import unittest
from unittest.mock import patch

from app.core.system_info import SystemInfoCollector


class SystemInfoCollectorTests(unittest.TestCase):
    def test_collect_returns_expected_keys(self) -> None:
        collector = SystemInfoCollector()
        snapshot = collector.collect()

        self.assertIn("computer", snapshot)
        self.assertIn("cpu", snapshot)
        self.assertIn("memory", snapshot)
        self.assertIn("disk", snapshot)
        self.assertIn("network", snapshot)
        self.assertIn("battery", snapshot)

        self.assertIsInstance(snapshot["computer"].get("hostname"), str)
        self.assertIsInstance(snapshot["cpu"].get("name"), str)
        self.assertIsInstance(snapshot["memory"].get("total_gb"), float)
        self.assertIsInstance(snapshot["disk"].get("total_gb"), float)

    @patch("app.core.system_info.psutil.virtual_memory")
    def test_collect_handles_partial_failures(self, mock_virtual_memory) -> None:
        mock_virtual_memory.side_effect = RuntimeError("boom")
        collector = SystemInfoCollector()
        snapshot = collector.collect()

        self.assertIn("computer", snapshot)
        self.assertEqual(snapshot["memory"]["total_gb"], 0.0)
        self.assertEqual(snapshot["memory"]["used_gb"], 0.0)
        self.assertEqual(snapshot["memory"]["percent"], 0.0)


if __name__ == "__main__":
    unittest.main()
