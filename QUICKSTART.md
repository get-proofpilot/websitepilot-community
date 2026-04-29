# Quickstart

## 1. Clone and install

```bash
git clone https://github.com/your-org/websitepilot-community.git
cd websitepilot-community
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

## 2. Run the no-key demo

```bash
websitepilot demo --output outputs/demo
```

## 3. Open the outputs

- `outputs/demo/websitepilot/audit.md`
- `outputs/demo/websitepilot/strategy.md`
- `outputs/demo/websitepilot/demo-brief.md`
- `outputs/demo/websitepilot/demo.html`
- `outputs/demo/salespilot/leads.csv`

## 4. Add your own lead CSV

Create a CSV with these columns:

```csv
business_name,domain,snippet
Example Roofing,https://example-roofing.com,roof repair contractor
```

Then run:

```bash
websitepilot leads --niche "roofer" --market "Denver, CO" --manual-csv my-leads.csv
```
