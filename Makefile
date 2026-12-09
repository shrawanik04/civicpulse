PY ?= python

.PHONY: pipeline ingest validate dashboard test

pipeline:   ## one command: run the whole pipeline
	$(PY) -m pipeline.run

ingest:
	$(PY) -m pipeline.ingest

validate:
	$(PY) -m pipeline.validate

dashboard:
	streamlit run dashboard/app.py

test:
	$(PY) -m pytest -q
