import csv
from pathlib import Path

files = [
    "olist_order_reviews_dataset.csv",
    "olist_geolocation_dataset.csv"
]

for name in files:
    source = Path("data") / name
    target = Path("data") / name.replace(".csv", "_mysql.tsv")

    with open(source, encoding="utf-8-sig", newline="") as src, \
         open(target, "w", encoding="utf-8", newline="") as dst:

        reader = csv.reader(src)
        next(reader)
        count = 0

        for row in reader:
            if not row:
                continue

            fields = [
                value.replace("\\", "\\\\")
                     .replace("\t", "\\t")
                     .replace("\r", "\\r")
                     .replace("\n", "\\n")
                if value != "" else "\\N"
                for value in row
            ]

            dst.write("\t".join(fields) + "\n")
            count += 1

        print(f"{target.name}: {count:,} records")