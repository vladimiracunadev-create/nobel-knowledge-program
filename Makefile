.PHONY: install test sync demo site audit
install:
	uv sync

test:
	uv run python -m unittest discover -s tests -v

audit:
	uv run python scripts/auditar_curriculo.py

sync:
	uv run nobel sync

demo:
	uv run nobel import-fixture

site:
	uv run nobel build-site
