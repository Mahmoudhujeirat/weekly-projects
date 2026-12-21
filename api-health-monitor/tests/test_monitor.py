import unittest
from unittest.mock import patch, MagicMock
from urllib.error import HTTPError, URLError
from monitor import check, run

class MonitorTests(unittest.TestCase):
    @patch("monitor.urlopen")
    def test_success(self, opener):
        opener.return_value.__enter__.return_value.status = 200
        self.assertTrue(check("https://example.com")["ok"])

    @patch("monitor.urlopen")
    def test_http_error(self, opener):
        opener.side_effect = HTTPError("https://example.com", 503, "Unavailable", {}, None)
        self.assertEqual(check("https://example.com")["status"], 503)

    @patch("monitor.urlopen", side_effect=URLError("offline"))
    def test_network_error(self, opener):
        self.assertFalse(check("https://example.com")["ok"])

    @patch("monitor.check")
    def test_run_order(self, checker):
        checker.side_effect = lambda url, timeout: {"url": url}
        self.assertEqual(run(["https://example.com/a", "https://example.com/b"]), [{"url": "https://example.com/a"}, {"url": "https://example.com/b"}])
