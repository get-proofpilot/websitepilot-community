from __future__ import annotations

import argparse
from pathlib import Path

from .agents.salespilot import SalesPilot
from .agents.websitepilot import WebsitePilot
from .models import BusinessInput
from .providers.crawler import MockCrawler, SimpleCrawler
from .providers.search import ManualCSVSearchProvider, MockSearchProvider


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="WebsitePilot Community CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    demo = sub.add_parser("demo", help="Run both agents in mock mode with no API keys")
    demo.add_argument("--output", default="outputs/demo")

    website = sub.add_parser("website", help="Run WebsitePilot for one business")
    website.add_argument("--business-name", required=True)
    website.add_argument("--domain", required=True)
    website.add_argument("--service", required=True)
    website.add_argument("--market", required=True)
    website.add_argument("--output", default="outputs/websitepilot")
    website.add_argument("--live-crawl", action="store_true", help="Fetch the real website instead of using mock HTML")

    leads = sub.add_parser("leads", help="Run SalesPilot lead scoring")
    leads.add_argument("--niche", required=True)
    leads.add_argument("--market", required=True)
    leads.add_argument("--count", type=int, default=10)
    leads.add_argument("--manual-csv", help="CSV with business_name/domain columns")
    leads.add_argument("--output", default="outputs/salespilot")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "demo":
        base = Path(args.output)
        WebsitePilot(crawler=MockCrawler.fixture("fake-electrician")).run(
            BusinessInput(
                business_name="Copper State Electric",
                domain="https://copperstate.example",
                service="electrician",
                market="Phoenix, AZ",
                brand_notes="Use a clean, trustworthy local-service design language.",
            ),
            output_dir=base / "websitepilot",
        )
        SalesPilot(
            search_provider=MockSearchProvider.fixture("electricians-phoenix"),
            crawler=MockCrawler.fixture("fake-electrician"),
        ).find_leads("electrician", "Phoenix, AZ", count=3, output_dir=base / "salespilot")
        print(f"Demo outputs written to {base}")
        return 0

    if args.command == "website":
        crawler = SimpleCrawler() if args.live_crawl else MockCrawler.fixture("fake-electrician")
        result = WebsitePilot(crawler=crawler).run(
            BusinessInput(
                business_name=args.business_name,
                domain=args.domain,
                service=args.service,
                market=args.market,
            ),
            output_dir=args.output,
        )
        print(f"WebsitePilot bundle written to {Path(args.output)}")
        print(f"Audit score: {result.audit['score']}")
        return 0

    if args.command == "leads":
        provider = ManualCSVSearchProvider(args.manual_csv) if args.manual_csv else MockSearchProvider.fixture("electricians-phoenix")
        results = SalesPilot(search_provider=provider, crawler=MockCrawler.fixture("fake-electrician")).find_leads(
            args.niche, args.market, count=args.count, output_dir=args.output
        )
        print(f"SalesPilot scored {len(results)} leads into {Path(args.output)}")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
