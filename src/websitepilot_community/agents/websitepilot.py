from __future__ import annotations

from pathlib import Path

from ..exporters import write_json, write_markdown
from ..models import BusinessInput, WebsitePilotResult
from ..providers.crawler import Crawler, MockCrawler
from ..scoring import score_website
from ..utils import ensure_dir, slugify


class WebsitePilot:
    """Community-safe website audit, strategy, and demo brief agent."""

    def __init__(self, crawler: Crawler | None = None):
        self.crawler = crawler or MockCrawler.fixture("fake-electrician")

    def run(self, business: BusinessInput, output_dir: str | Path = "./outputs/websitepilot") -> WebsitePilotResult:
        output = ensure_dir(output_dir)
        html = self.crawler.fetch(business.domain)
        website_score = score_website(html, target_service=business.service, target_market=business.market)

        audit = self._build_audit(business, website_score)
        strategy = self._build_strategy(business, website_score)
        demo_brief = self._build_demo_brief(business, audit, strategy)
        demo_html = self._build_demo_html(business, strategy, demo_brief)

        files = {
            "audit_md": write_markdown(output / "audit.md", "Website Audit", audit),
            "strategy_md": write_markdown(output / "strategy.md", "Website Strategy", strategy),
            "demo_brief_md": write_markdown(output / "demo-brief.md", "Homepage Demo Brief", demo_brief),
            "demo_html": output / "demo.html",
            "result_json": output / "result.json",
        }
        files["demo_html"].write_text(demo_html, encoding="utf-8")
        write_json(files["result_json"], {"audit": audit, "strategy": strategy, "demo_brief": demo_brief})

        return WebsitePilotResult(audit=audit, strategy=strategy, demo_brief=demo_brief, files=files)

    def _build_audit(self, business: BusinessInput, website_score) -> dict:
        return {
            "business_name": business.business_name,
            "domain": business.domain,
            "service": business.service,
            "market": business.market,
            "score": website_score.total,
            "summary": self._summary_from_score(website_score.total, business),
            "top_issues": website_score.issues[:6],
            "strengths": website_score.strengths[:6],
            "recommended_focus": self._recommended_focus(website_score.total),
        }

    def _build_strategy(self, business: BusinessInput, website_score) -> dict:
        service_slug = slugify(business.service)
        market_slug = slugify(business.market.split(",")[0])
        return {
            "primary_search_target": f"{business.service} in {business.market}",
            "homepage_thesis": f"Position {business.business_name} as the clear, trusted {business.service} choice for {business.market}.",
            "primary_conversion_action": "Call, quote request, or schedule consultation",
            "page_system": [
                f"/{service_slug}/",
                f"/{service_slug}-{market_slug}/",
                "/reviews/",
                "/service-areas/",
                "/contact/",
            ],
            "trust_stack": ["reviews", "license/insurance proof", "project photos", "clear process", "guarantee or warranty"],
            "content_plan": [
                f"Core {business.service} service page",
                f"{business.market} location page",
                "FAQ content that answers pricing, timing, and trust objections",
                "Before/after or proof section for higher buyer confidence",
            ],
            "priority": self._recommended_focus(website_score.total),
        }

    def _build_demo_brief(self, business: BusinessInput, audit: dict, strategy: dict) -> dict:
        return {
            "homepage_thesis": strategy["homepage_thesis"],
            "hero_h1": f"{business.service.title()} in {business.market}",
            "hero_subcopy": f"Fast, trustworthy help from a local team. Built to make {business.business_name} easy to understand, trust, and contact.",
            "sections": [
                "Hero with service, market, phone, and quote CTA",
                "Trust strip with reviews, licensing, response time, and service area",
                "Priority services with links to dedicated pages",
                "Process section that reduces buyer anxiety",
                "Reviews and proof gallery",
                "Service-area section",
                "FAQ and final CTA",
            ],
            "copy_angle": "Trusted local specialist with proof, clarity, and low-friction contact path",
            "must_fix_from_audit": audit["top_issues"],
            "brand_notes": business.brand_notes or "Use the real logo, colors, photos, and visible brand cues when available.",
        }

    def _build_demo_html(self, business: BusinessInput, strategy: dict, demo_brief: dict) -> str:
        sections = "\n".join(f"<li>{section}</li>" for section in demo_brief["sections"])
        services = "\n".join(f"<li>{page}</li>" for page in strategy["page_system"])
        return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{business.business_name} | {business.service.title()} in {business.market}</title>
  <style>
    body {{ margin: 0; font-family: Inter, Arial, sans-serif; color: #172033; background: #f7f8fb; }}
    header {{ background: #111827; color: white; padding: 72px 8vw; }}
    main {{ padding: 48px 8vw; }}
    section {{ background: white; border-radius: 24px; padding: 28px; margin: 22px 0; box-shadow: 0 14px 40px rgba(15, 23, 42, .08); }}
    .cta {{ display: inline-block; background: #38f29b; color: #07110c; padding: 14px 20px; border-radius: 999px; font-weight: 800; text-decoration: none; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; }}
    h1 {{ font-size: clamp(38px, 7vw, 76px); line-height: .95; max-width: 900px; }}
    p {{ font-size: 18px; line-height: 1.6; max-width: 760px; }}
  </style>
</head>
<body>
  <header>
    <p>{business.business_name}</p>
    <h1>{demo_brief['hero_h1']}</h1>
    <p>{demo_brief['hero_subcopy']}</p>
    <a class="cta" href="#contact">Request a Quote</a>
  </header>
  <main>
    <section><h2>Why Customers Choose Us</h2><div class="grid"><p>Licensed and insured</p><p>Local service team</p><p>Clear estimates</p><p>Review-backed work</p></div></section>
    <section><h2>Priority Services</h2><ul>{services}</ul></section>
    <section><h2>Recommended Homepage Flow</h2><ul>{sections}</ul></section>
    <section id="contact"><h2>Ready for Service?</h2><p>Call, schedule, or request a quote. Keep the form short and keep the phone visible on mobile.</p><a class="cta" href="tel:+15555550142">Call Now</a></section>
  </main>
</body>
</html>"""

    def _summary_from_score(self, score: int, business: BusinessInput) -> str:
        if score < 60:
            return f"{business.business_name} has a clear website sales opportunity: the current site likely does not prove enough trust, service depth, or local relevance."
        if score < 80:
            return f"{business.business_name} has a workable base, but the site can be sharpened into a stronger local sales asset."
        return f"{business.business_name} has a solid starting point. The opportunity is strategy, page depth, and conversion polish."

    def _recommended_focus(self, score: int) -> str:
        if score < 60:
            return "Rebuild the homepage story and add core service/location pages."
        if score < 80:
            return "Improve conversion path, trust proof, and page depth."
        return "Add strategic SEO pages and proof-driven conversion improvements."
