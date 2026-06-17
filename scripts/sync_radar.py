"""
Sortlist Radar to markdown sync.

Reads CSV exports dropped into market/signals/_inbox/ and converts each row
into one markdown file in market/signals/, then deletes the processed CSV.

Setup:
  1. Log in to https://radar.sortlist.com and export daily signals as CSV
  2. Drop the CSV into market/signals/_inbox/
  3. Run this script (or let cron run it nightly)

Adjust the column-name lookups below to match your Radar export schema.
"""
import os
import csv
import glob
import re
from datetime import datetime

BRAIN = os.path.expanduser("~/company-brain")
INBOX = f"{BRAIN}/market/signals/_inbox"
OUT = f"{BRAIN}/market/signals"
os.makedirs(INBOX, exist_ok=True)


def slug(s):
    return re.sub(r"[^a-z0-9-]+", "-", s.lower()).strip("-")[:60] or "untitled"


def main():
    csv_files = glob.glob(f"{INBOX}/*.csv")
    if not csv_files:
        print("No CSVs in inbox.")
        return

    processed = 0
    for csv_path in csv_files:
        with open(csv_path, newline="") as f:
            for row in csv.DictReader(f):
                # Adjust these column names to match your Radar export
                company = row.get("company") or row.get("Company") or "unknown"
                signal = row.get("signal_type") or row.get("Signal") or "intent"
                date = row.get("date") or row.get("Date") or str(datetime.now().date())

                name = f"{slug(company)}-{slug(signal)}"
                md = f"# {company} / {signal}\n\n_Captured: {date}_\n\n"
                for k, v in row.items():
                    if v:
                        md += f"- **{k}**: {v}\n"

                with open(f"{OUT}/{name}.md", "w") as fout:
                    fout.write(md)
                processed += 1

        os.remove(csv_path)

    print(f"Processed {processed} signals from {len(csv_files)} CSV file(s).")


if __name__ == "__main__":
    main()
