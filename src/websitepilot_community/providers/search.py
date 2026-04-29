from __future__ import annotations

import csv
from pathlib import Path

from ..models import LeadCandidate


class SearchProvider:
    def search(self, query: str, count: int = 10) -> list[LeadCandidate]:
        raise NotImplementedError


class MockSearchProvider(SearchProvider):
    def __init__(self, candidates: list[LeadCandidate]):
        self.candidates = candidates

    @classmethod
    def fixture(cls, name: str) -> "MockSearchProvider":
        if name == "electricians-phoenix":
            return cls([
                LeadCandidate("Copper State Electric", "https://copperstate.example", "mock", "Phoenix electrician with a thin site"),
                LeadCandidate("Desert Panel Pros", "https://desertpanelpros.example", "mock", "Panel upgrade contractor"),
                LeadCandidate("Arc Light Services", "https://arclight.example", "mock", "Residential electrical repairs"),
                LeadCandidate("Valley Wire Co", "https://valleywire.example", "mock", "Service area page opportunity"),
            ])
        return cls([
            LeadCandidate("Sample Local Co", "https://sample-local.example", "mock", "Generic sample lead"),
            LeadCandidate("Example Services", "https://example-services.example", "mock", "Generic sample lead"),
        ])

    def search(self, query: str, count: int = 10) -> list[LeadCandidate]:
        return self.candidates[:count]


class ManualCSVSearchProvider(SearchProvider):
    def __init__(self, csv_path: str | Path):
        self.csv_path = Path(csv_path)

    def search(self, query: str, count: int = 10) -> list[LeadCandidate]:
        rows: list[LeadCandidate] = []
        with self.csv_path.open(newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                domain = row.get("domain") or row.get("website") or row.get("url")
                name = row.get("business_name") or row.get("name") or domain
                if domain:
                    rows.append(LeadCandidate(name, domain, "manual_csv", row.get("snippet", "")))
        return rows[:count]
