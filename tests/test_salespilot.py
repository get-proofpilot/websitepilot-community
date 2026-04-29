from websitepilot_community.agents.salespilot import SalesPilot
from websitepilot_community.providers.search import MockSearchProvider
from websitepilot_community.providers.crawler import MockCrawler


def test_salespilot_finds_scores_and_exports_leads(tmp_path):
    agent = SalesPilot(
        search_provider=MockSearchProvider.fixture("electricians-phoenix"),
        crawler=MockCrawler.fixture("fake-electrician"),
    )

    results = agent.find_leads(niche="electrician", market="Phoenix, AZ", count=3, output_dir=tmp_path)

    assert len(results) == 3
    assert results[0].priority in {"high", "medium", "low"}
    assert (tmp_path / "leads.csv").exists()
    assert (tmp_path / "leads.md").exists()
    assert "sales_angle" in (tmp_path / "leads.csv").read_text()
