"""Load data/<sector>/*.csv into data/<sector>.duckdb, one table per file."""
import pathlib
import sys

import duckdb

sector = sys.argv[1] if len(sys.argv) > 1 else 'app'
src = pathlib.Path('data') / sector
db = pathlib.Path('data') / f'{sector}.duckdb'
files = sorted(src.glob('*.csv'))
if not files:
    sys.exit(f'no CSV in {src}: run make data SECTOR={sector} first')
con = duckdb.connect(str(db))
for f in files:
    con.execute(f'CREATE OR REPLACE TABLE {f.stem} AS SELECT * FROM read_csv_auto(?, header=true)', [str(f)])
    n = con.execute(f'SELECT COUNT(*) FROM {f.stem}').fetchone()[0]
    print(f'  {f.stem:<20} {n:>9,} rows')
print(f'{db}: {len(files)} tables')
