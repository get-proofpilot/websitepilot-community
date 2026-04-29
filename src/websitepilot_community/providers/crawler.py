from __future__ import annotations

from urllib.request import Request, urlopen


class Crawler:
    def fetch(self, url: str) -> str:
        raise NotImplementedError


class MockCrawler(Crawler):
    def __init__(self, html: str):
        self.html = html

    @classmethod
    def fixture(cls, name: str) -> "MockCrawler":
        fixtures = {
            "fake-electrician": """
                <html><head><title>Copper State Electric</title></head>
                <body>
                  <h1>Electrical Repair</h1>
                  <p>Call us for home electrical repair, lighting, panel upgrades, EV chargers, and troubleshooting.</p>
                  <p>Licensed and insured electricians serving Phoenix, Scottsdale, Mesa, Chandler, and Tempe.</p>
                  <p>Reviews from local homeowners mention clean work, fast scheduling, and fair estimates.</p>
                  <a href='/services'>Services</a><a href='/panel-upgrades'>Panel Upgrades</a>
                  <a href='/ev-chargers'>EV Chargers</a><a href='/reviews'>Reviews</a><a href='/contact'>Contact</a>
                  <strong>(602) 555-0142</strong>
                </body></html>
            """,
            "fake-roofing-company": """
                <html><head><title>Summit Ridge Roofing</title></head>
                <body><h1>Roof Repair and Replacement</h1><p>Free estimate. Licensed roofing crew.</p></body></html>
            """,
        }
        return cls(fixtures.get(name, fixtures["fake-electrician"]))

    def fetch(self, url: str) -> str:
        return self.html


class SimpleCrawler(Crawler):
    def __init__(self, timeout: int = 12):
        self.timeout = timeout

    def fetch(self, url: str) -> str:
        req = Request(
            url,
            headers={
                "User-Agent": "WebsitePilotCommunity/0.1 (+https://github.com/your-org/websitepilot-community)",
                "Accept": "text/html,application/xhtml+xml",
            },
        )
        with urlopen(req, timeout=self.timeout) as response:
            content_type = response.headers.get("content-type", "")
            if "text/html" not in content_type and "application/xhtml" not in content_type:
                return ""
            return response.read(1_500_000).decode("utf-8", errors="replace")
