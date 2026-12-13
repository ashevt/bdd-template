PYTHON ?= .venv/bin/python

.PHONY: setup check example specs strict test
setup:
	python3 -m venv .venv
	$(PYTHON) -m pip install -r requirements-dev.txt

check: test example specs

test:
	$(PYTHON) -m unittest discover -s tests -v

example:
	$(PYTHON) scripts/check.py --example --strict

specs:
	$(PYTHON) scripts/check.py

strict:
	$(PYTHON) scripts/check.py --strict
