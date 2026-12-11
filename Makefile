# d8a-ds-workbench
#
#   make setup              install Python and the libraries (uv, once)
#   make data SECTOR=app    download your company's tables and build data/<sector>.duckdb
#   make check              what is installed, what the database holds, green when ready
#   make lab                open Jupyter Lab
#   make test               run the tests in tests/
#
# SECTOR: app (Lumen) | finance (Kestrel Card) | ecommerce (Fernhill) | health (Calder Health)

SECTOR ?= app
DATASETS := https://d8a.academy/datasets/ds
FILES_app := plans subscribers monthly_activity cancellations crm_profile experiment_assignments experiment_outcomes tickets llm_pilot_outputs scoring_2026_01 outcomes_2026_01 daily_trial_starts calendar_events
FILES_finance := merchants cardholders transactions chargebacks experiment_assignments experiment_outcomes letters llm_pilot_outputs transactions_2026_01 outcomes_2026_01 daily_disputes calendar_events
FILES_ecommerce := categories customers orders reviews experiment_sessions experiment_outcomes questions llm_pilot_outputs scoring_2026_01 outcomes_2026_01 daily_orders calendar_events
FILES_health := clinics patients appointments experiment_appointments experiment_outcomes referrals llm_pilot_outputs bookings_2026_01 outcomes_2026_01

.PHONY: setup data check lab test

setup:
	@command -v uv >/dev/null || { echo "uv is not installed: https://docs.astral.sh/uv/getting-started/installation/"; exit 1; }
	uv sync

data:
	@test -n "$(FILES_$(SECTOR))" || { echo "unknown SECTOR $(SECTOR) (app | finance | ecommerce | health)"; exit 1; }
	@mkdir -p data/$(SECTOR)
	@for f in $(FILES_$(SECTOR)); do curl -fsSL $(DATASETS)/$(SECTOR)/$$f.csv -o data/$(SECTOR)/$$f.csv || exit 1; done
	uv run python scripts/build_duckdb.py $(SECTOR)

check:
	uv run python scripts/check.py $(SECTOR)

lab:
	uv run jupyter lab

test:
	uv run pytest -q || [ $$? -eq 5 ]  # 5 = no tests yet
