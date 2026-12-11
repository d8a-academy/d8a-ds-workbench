"""What is installed and what the database holds. Ends with a green line when ready."""
import importlib
import pathlib
import platform
import sys

sector = sys.argv[1] if len(sys.argv) > 1 else 'app'
ok = True


def line(good, text, fix=''):
    global ok
    ok = ok and good
    print(('  ✓ ' if good else '  ✗ ') + text + ('' if good else f'   ({fix})'))


print(f'd8a-ds-workbench check, sector {sector}')
line(sys.version_info >= (3, 10), f'Python {platform.python_version()}', 'Python 3.10 to 3.12: uv installs it with make setup')
for name in ['pandas', 'numpy', 'sklearn', 'scipy', 'statsmodels', 'duckdb', 'shap', 'matplotlib']:
    try:
        m = importlib.import_module(name)
        line(True, f'{name} {getattr(m, "__version__", "")}')
    except Exception as e:  # noqa: BLE001
        line(False, f'{name} missing', 'run make setup')
try:
    import lightgbm  # noqa: F401
    print('  · lightgbm installed (optional)')
except Exception:  # noqa: BLE001
    print('  · lightgbm not installed (optional: uv sync --extra boost; on a Mac, brew install libomp first)')
db = pathlib.Path('data') / f'{sector}.duckdb'
if db.exists():
    import duckdb
    con = duckdb.connect(str(db), read_only=True)
    tables = [r[0] for r in con.execute('SHOW TABLES').fetchall()]
    line(bool(tables), f'{db}: {len(tables)} tables', f'make data SECTOR={sector}')
    for t in tables:
        print(f'      {t:<20} {con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]:>9,} rows')
else:
    line(False, f'{db} not found', f'make data SECTOR={sector}')
print('\n  \U0001F7E2 green: ready to work' if ok else '\n  \U0001F534 not ready: fix the line with the cross')
sys.exit(0 if ok else 1)
