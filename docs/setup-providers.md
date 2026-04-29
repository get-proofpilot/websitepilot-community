# Setup Providers

The repo ships with no-key defaults. Production users can add providers later.

Recommended provider interfaces:

- `SearchProvider.search(query, count)` returns `LeadCandidate` objects.
- `Crawler.fetch(url)` returns HTML.
- `LLMProvider.complete(prompt)` returns generated text.

Keep credentials in `.env`, never commit them. Use `.env.example` as the public template.
