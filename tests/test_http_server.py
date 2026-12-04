import unittest

from src.http_server import handle_request


class TestHTTPServer(unittest.TestCase):

    def test_health(self):
        self.assertEqual(
            handle_request("/health"),
            (200, {"status": "ok"})
        )

    def test_add(self):
        self.assertEqual(
            handle_request("/add?a=2&b=3"),
            (200, {"result": 5})
        )

    def test_invalid_parameters(self):
        self.assertEqual(
            handle_request("/add?a=abc&b=3"),
            (400, {"error": "Invalid parameters"})
        )


if __name__ == "__main__":
    unittest.main()
