.PHONY: install test lint secret-scan demo clean

install:
	python3 -m pip install -e .[dev]

test:
	python3 -m pytest -q

lint:
	python3 -m ruff check src tests scripts

secret-scan:
	python3 scripts/secret_scan.py .

demo:
	websitepilot demo --output outputs/demo

clean:
	rm -rf outputs .pytest_cache .ruff_cache dist build *.egg-info
