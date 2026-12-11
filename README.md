# d8a-ds-workbench

The workbench of the D8A Academy Data Scientist path. One repository per project, created from this template: Python, Jupyter, DuckDB and your company's data, set up with three commands. Everything runs on a laptop CPU.

## Set up (once per project, about 10 minutes the first time)

1. Click **Use this template**, then **Create a new repository**. Name it after the project, for example `lumen-churn-model`. Public, so the project check can read it.
2. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) if you do not have it. It installs the right Python for you.
3. Clone your repository, then:

```bash
make setup              # Python and the libraries, pinned
make data SECTOR=app    # your company's tables, loaded into data/app.duckdb
make check              # green when ready
make lab                # Jupyter Lab in your browser
```

`SECTOR` is your sector: `app` (Lumen, subscriptions), `finance` (Kestrel Card), `ecommerce` (Fernhill), `health` (Calder Health). On GitHub, set it once as an Actions variable (Settings, Secrets and variables, Actions, Variables: `SECTOR`), so the checks download your sector's data; without it they use `app`.

Close your notebook kernels before `make data`: DuckDB lets only one process write the database file.

No install at all? Open `notebooks/00-start-here.ipynb` in Google Colab with the badge at its top: it downloads the data itself. For your own project in Colab, first clone your repository in a cell (`!git clone https://github.com/<you>/<your-repo>.git` then `%cd <your-repo>/notebooks`), so paths like `../sql/training_table.sql` work as they do on your laptop.

## What is in it

| Path | What for |
|---|---|
| `notebooks/` | your analysis; `00-start-here.ipynb` shows the pattern: SQL in DuckDB, a pandas DataFrame out |
| `sql/` | every query that builds a table you train on, one file per table |
| `data/` | the CSVs and the DuckDB file (`make data`), never committed |
| `scripts/` | the loader and the check |
| `tests/` | your tests (`make test`); the CI runs them on every push |
| `.github/workflows/check.yml` | runs `make data` and `make check` on every push |

## Libraries

pandas, NumPy, SciPy, statsmodels, scikit-learn (including `HistGradientBoostingClassifier`, a gradient boosting model that needs nothing else), DuckDB, SHAP, matplotlib, Jupyter Lab. LightGBM and XGBoost are optional: `uv sync --extra boost` (on a Mac, `brew install libomp` first).
