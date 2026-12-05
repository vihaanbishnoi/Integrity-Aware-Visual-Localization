PYTHON ?= python

.PHONY: run test benchmark install
run:
	$(PYTHON) -m src.main
test:
	$(PYTHON) -m pytest
benchmark:
	$(PYTHON) benchmarks/benchmark.py
install:
	$(PYTHON) -m pip install -r requirements.txt
