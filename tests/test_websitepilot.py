from websitepilot_community.agents.websitepilot import WebsitePilot
from websitepilot_community.models import BusinessInput
from websitepilot_community.providers.crawler import MockCrawler


def test_websitepilot_generates_full_bundle_in_mock_mode(tmp_path):
    agent = WebsitePilot(crawler=MockCrawler.fixture("fake-electrician"))

    result = agent.run(
        BusinessInput(
            business_name="Copper State Electric",
            domain="https://copperstate.example",
            service="electrician",
            market="Phoenix, AZ",
        ),
        output_dir=tmp_path,
    )

    assert result.audit["business_name"] == "Copper State Electric"
    assert result.strategy["primary_search_target"] == "electrician in Phoenix, AZ"
    assert result.demo_brief["homepage_thesis"]
    assert (tmp_path / "audit.md").exists()
    assert (tmp_path / "strategy.md").exists()
    assert (tmp_path / "demo-brief.md").exists()
    assert (tmp_path / "demo.html").exists()
