from __future__ import annotations

import re

from .models import LeadScore, WebsiteScore
from .utils import html_to_text

PHONE_RE = re.compile(r"(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}")
CTA_WORDS = ("call", "quote", "estimate", "schedule", "book", "contact", "consultation")
TRUST_WORDS = ("review", "testimonial", "licensed", "insured", "certified", "warranty", "guarantee")


def score_website(html: str, target_service: str, target_market: str) -> WebsiteScore:
    text = html_to_text(html)
    lower = text.lower()
    html_lower = html.lower()
    service = target_service.lower()
    market_terms = [part.strip().lower() for part in re.split(r"[,/]", target_market) if part.strip()]

    signals = {
        "has_phone": bool(PHONE_RE.search(text)),
        "has_service_language": service in lower,
        "has_market_language": any(term in lower for term in market_terms),
        "has_cta": any(word in lower for word in CTA_WORDS),
        "has_trust": any(word in lower for word in TRUST_WORDS),
        "has_h1": "<h1" in html_lower,
        "has_title": "<title" in html_lower,
        "has_enough_content": len(text.split()) >= 120,
        "has_multiple_pages": html_lower.count("href=") >= 5,
    }

    score = 100
    issues: list[str] = []
    strengths: list[str] = []

    penalties = {
        "has_phone": (18, "No obvious phone number found", "Phone number is visible"),
        "has_service_language": (12, f"Primary service '{target_service}' is not clearly stated", "Primary service is visible"),
        "has_market_language": (10, f"Target market '{target_market}' is not clearly stated", "Market language is present"),
        "has_cta": (10, "Weak or unclear call to action", "Clear call to action exists"),
        "has_trust": (12, "Weak trust proof, reviews, licensing, or guarantees", "Trust proof is present"),
        "has_h1": (8, "Missing obvious H1 structure", "H1 structure exists"),
        "has_title": (5, "Missing title tag", "Title tag exists"),
        "has_enough_content": (18, "Thin page content", "Page has useful content depth"),
        "has_multiple_pages": (7, "Thin navigation or weak page depth", "Navigation suggests multiple service pages"),
    }

    for key, (penalty, issue, strength) in penalties.items():
        if signals[key]:
            strengths.append(strength)
        else:
            score -= penalty
            issues.append(issue)

    return WebsiteScore(total=max(0, min(100, score)), issues=issues, strengths=strengths, signals=signals)


def build_sales_angle(score: WebsiteScore, niche: str, market: str) -> str:
    if score.total < 55:
        return f"Lead with the visibility and trust gap: their {niche} site does not clearly prove service, market, trust, and contact path for {market}."
    if score.total < 75:
        return f"Lead with a conversion upgrade: they have a usable site, but the page depth and trust path are likely costing {market} jobs."
    return "Lead with a growth strategy: the site is decent, so the opportunity is stronger service pages, local pages, and a sharper offer."


def score_lead(business_name: str, domain: str, html: str, niche: str, market: str) -> LeadScore:
    website_score = score_website(html, target_service=niche, target_market=market)
    if website_score.total < 60:
        priority = "high"
        recommended_tier = "Full WebsitePilot bundle"
    elif website_score.total < 80:
        priority = "medium"
        recommended_tier = "Standard audit plus homepage brief"
    else:
        priority = "low"
        recommended_tier = "Light strategy note"

    return LeadScore(
        business_name=business_name,
        domain=domain,
        website_score=website_score,
        priority=priority,
        sales_angle=build_sales_angle(website_score, niche=niche, market=market),
        recommended_tier=recommended_tier,
    )
