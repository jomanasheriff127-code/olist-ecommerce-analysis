import csv
from pathlib import Path

results_dir = Path("results")
output_dir = results_dir / "csv"
output_dir.mkdir(exist_ok=True)

files = [
    "business_analysis",
    "advanced_analysis"
]

for name in files:
    source = results_dir / f"{name}.txt"
    tables = []
    rows = []

    for line in source.read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            row = [
                value.strip()
                for value in line.strip().strip("|").split("|")
            ]
            rows.append(row)

        elif rows and line.startswith("+"):
            if len(rows) > 1:
                tables.append(rows)
                rows = []

    if len(rows) > 1:
        tables.append(rows)

    for index, table in enumerate(tables, start=1):
        target = output_dir / f"{name}_{index:02d}.csv"

        with open(target, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(table)

        print(f"{target.name}: {len(table) - 1} rows")