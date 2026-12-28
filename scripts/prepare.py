"""Download UCI 350 and reshape its payment history for PostgreSQL."""
import csv
from collections import Counter
from pathlib import Path
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
source = DATA / "uci350.csv"
if not source.exists():
    temporary = source.with_suffix(".part")
    urlretrieve("https://archive.ics.uci.edu/static/public/350/data.csv", temporary)
    temporary.replace(source)

ids = set()
counts = Counter()
with source.open(newline="") as raw, (DATA / "payments.tmp").open("w", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["client_id", "month", "status_code"])
    for row in csv.DictReader(raw):
        client = int(row["ID"])
        if client in ids:
            raise ValueError(f"Duplicate ID {client}")
        ids.add(client)
        for month in range(4, 10):
            code = int(row[f"X{15-month}"])
            if not -2 <= code <= 9:
                raise ValueError(f"Unexpected code {code}")
            writer.writerow([client, f"2005-{month:02}-01", code])
            counts[code] += 1
if len(ids) != 30000:
    raise ValueError(f"Unexpected client count {len(ids)}")
(DATA / "payments.tmp").replace(DATA / "payments.csv")
print(f"{len(ids)} clients, {sum(counts.values())} observations")
print("Status counts:", dict(sorted(counts.items())))
