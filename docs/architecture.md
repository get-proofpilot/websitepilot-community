# Architecture

WebsitePilot Community is split into agents, providers, scoring, and exporters.

## Agents

- `WebsitePilot`: turns one business into an audit, strategy, demo brief, and static HTML demo.
- `SalesPilot`: turns a market and niche into a scored lead list.

## Providers

Providers are replaceable adapters. The default repo ships with mock and local providers so the project works immediately.

- Search provider: returns lead candidates.
- Crawler provider: returns website HTML.
- LLM provider: optional text generation layer.
- Exporters: write local CSV, Markdown, JSON, and HTML.

## Core flow

SalesPilot:

1. Search or import leads.
2. Crawl each domain.
3. Score the website.
4. Generate a sales angle.
5. Export CSV, Markdown, and JSON.

WebsitePilot:

1. Crawl one domain.
2. Score the website.
3. Create an audit summary.
4. Convert issues into strategy.
5. Create a homepage demo brief.
6. Generate a simple static demo page.

## Why mock mode matters

A public repo should work immediately after clone. Mock mode makes the project testable and useful without paid APIs.
