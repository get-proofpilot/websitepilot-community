# WebsitePilot Community

A public, community-safe starter repo for building website sales agents.

It contains two agents:

1. **WebsitePilot Community**: audits a local business website, creates a website strategy, writes a homepage demo brief, and generates a simple static demo page.
2. **SalesPilot Community**: finds or imports leads, scores their websites, writes a sales angle, and exports a lead list.

This repo is designed to be useful without exposing private agency systems, client data, internal prompts, Slack automation, ClickUp workflows, or credentials.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
websitepilot demo --output outputs/demo
```

The demo mode uses deterministic mock data, so it runs with no API keys.

## Run WebsitePilot for one business

```bash
websitepilot website \
  --business-name "Copper State Electric" \
  --domain "https://example.com" \
  --service "electrician" \
  --market "Phoenix, AZ" \
  --output outputs/copper-state
```

Add `--live-crawl` if you want to fetch the real website with the built-in simple crawler.

## Run SalesPilot from a manual CSV

```bash
websitepilot leads \
  --niche "roofer" \
  --market "Austin, TX" \
  --manual-csv examples/manual-leads/leads.csv \
  --output outputs/roofers-austin
```

## What gets generated

WebsitePilot outputs:

- `audit.md`
- `strategy.md`
- `demo-brief.md`
- `demo.html`
- `result.json`

SalesPilot outputs:

- `leads.csv`
- `leads.md`
- `leads.json`

## Adapter model

The code is intentionally provider-agnostic:

- Search provider: mock or manual CSV by default, replace with Serper, Tavily, DataForSEO, or another provider.
- Crawler provider: mock or simple urllib crawler by default, replace with Firecrawl, Playwright, or browser automation.
- LLM provider: mock by default, replace with OpenAI, Anthropic, Gemini, OpenRouter, or a local model.
- Export provider: local Markdown, CSV, JSON, and HTML by default, replace with Google Docs, Sheets, Notion, Airtable, or a CRM.

## Safety boundary

This repo intentionally excludes:

- private client examples
- private prompt chains
- Slack or ClickUp automation
- Google Drive delivery workflows
- internal ProofPilot branding assets
- credentials or live tokens
- production databases, logs, or state

## Development

```bash
make test
make lint
make secret-scan
make demo
```

## License

MIT. Use it, fork it, modify it, and share your own version.
