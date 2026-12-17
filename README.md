# CivicPulse: Service Analytics for Kshipra Jal Seva Limited

Phase 1 (Release 1.0) of the LogicVeda CivicPulse project: load twelve months of
complaint data, check it, build a warehouse, compute measures, show a dashboard and
answer the client's question about late leak repairs.

## Setup (Python 3.11 or newer)

```bash
git clone <team-repo-url>
cd civicpulse
python3.11 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python --version                 # must show 3.11 or higher
pip install -r requirements.txt
```

## Run

```bash
make pipeline     # one command: runs the whole pipeline (currently a stub)
make ingest       # loader
make validate     # row checks
make dashboard    # Streamlit dashboard
make test         # pytest
```

No `make` on Windows? Use `python -m pipeline.run`.

Docker: `docker build -t civicpulse . && docker run --rm civicpulse`

## Data and privacy

Put the client files in `data/raw/`. They are never committed: they contain names and
phone numbers. No personal data may appear in the dashboard, logs, report or repo.

## Folders

`pipeline/` loader and checks, `sql/` warehouse tables, `metrics/` each measure defined
once, `dashboard/` Streamlit app, `tests/`, `docs/decision-log.md`.

## Team

| Role | Name |
|------|------|
| Loader |Shrawani Kulkarni |
| Checks |Shrawani Kulkarni |
| Warehouse |Shrawani Kulkarni |
| Measures |Shrawani Kulkarni |
| Dashboard and report |Shrawani Kulkarni |
