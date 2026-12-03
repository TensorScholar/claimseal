.PHONY: quality security test demo build release-check

quality:
	ruff format --check .
	ruff check .
	mypy src/claimseal

security:
	python scripts/check_architecture.py
	python scripts/security_scan.py
	python scripts/secret_scan.py

test:
	pytest --cov=claimseal --cov-branch --cov-report=term-missing

demo:
	claimseal demo

build:
	python -m build

release-check: quality security test demo build
