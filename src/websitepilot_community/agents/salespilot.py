from __future__ import annotations

from pathlib import Path

from ..exporters import write_csv, write_json
from ..models import LeadScore
from ..providers.crawler import Crawler, MockCrawler
from ..providers.search import MockSearchProvider, SearchProvider
from ..scoring import score_lead
from ..utils import ensure_dir


class SalesPilot:
    """Community-safe lead discovery and scoring agent."""

    def __init__(self, search_provider: SearchProvider | None = None, crawler: Crawler | None = None):
        self.search_provider = search_provider or MockSearchProvider.fixture("electricians-phoenix")
        self.crawler = crawler or MockCrawler.fixture("fake-electrician")

    def find_leads(self, niche: str, market: str, count: int = 10, output_dir: str | Path = "./outputs/salespilot") -> list[LeadScore]:
        output = ensure_dir(output_dir)
        query = f"{niche} {market} -directory -yelp -angi"
        candidates = self.search_provider.search(query, count=count)
        results: list[LeadScore] = []

        for candidate in candidates:
            html = self.crawler.fetch(candidate.domain)
            results.append(score_lead(candidate.business_name, candidate.domain, html, niche=niche, market=market))

        results.sort(key=lambda item: (item.priority != "high", item.website_score.total))
        write_csv(output / "leads.csv", [r.to_row() for r in results])
        write_json(output / "leads.json", [r.to_row() for r in results])
        (output / "leads.md").write_text(self._markdown(results, niche=niche, market=market), encoding="utf-8")
        return results

    def _markdown(self, results: list[LeadScore], niche: str, market: str) -> str:
        lines = [f"# SalesPilot Lead List: {niche.title()} in {market}", ""]
        for idx, result in enumerate(results, start=1):
            lines.extend([
                f"## {idx}. {result.business_name}",
                f"- Domain: {result.domain}",
                f"- Website score: {result.website_score.total}",
                f"- Priority: {result.priority}",
                f"- Recommended tier: {result.recommended_tier}",
                f"- Sales angle: {result.sales_angle}",
                f"- Issues: {', '.join(result.website_score.issues) or 'None flagged'}",
                "",
            ])
        return "\n".join(lines)
