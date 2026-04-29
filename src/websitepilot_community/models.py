from __future__ import annotations

from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class BusinessInput:
    business_name: str
    domain: str
    service: str
    market: str
    competitors: list[str] = field(default_factory=list)
    brand_notes: str = ""


@dataclass(frozen=True)
class LeadCandidate:
    business_name: str
    domain: str
    source: str = "mock"
    snippet: str = ""


@dataclass(frozen=True)
class WebsiteScore:
    total: int
    issues: list[str]
    strengths: list[str]
    signals: dict[str, bool]


@dataclass(frozen=True)
class LeadScore:
    business_name: str
    domain: str
    website_score: WebsiteScore
    priority: str
    sales_angle: str
    recommended_tier: str

    def to_row(self) -> dict[str, Any]:
        return {
            "business_name": self.business_name,
            "domain": self.domain,
            "website_score": self.website_score.total,
            "priority": self.priority,
            "recommended_tier": self.recommended_tier,
            "sales_angle": self.sales_angle,
            "issues": "; ".join(self.website_score.issues),
            "strengths": "; ".join(self.website_score.strengths),
        }


@dataclass(frozen=True)
class WebsitePilotResult:
    audit: dict[str, Any]
    strategy: dict[str, Any]
    demo_brief: dict[str, Any]
    files: dict[str, Path]

    def as_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["files"] = {k: str(v) for k, v in self.files.items()}
        return data
