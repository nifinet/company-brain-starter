"""
Notion to markdown sync.

Reads pages from one or more Notion databases and writes them as markdown
files into the matching subfolder of the company brain.

Setup:
  1. Create an internal integration at https://notion.so/my-integrations
  2. Copy the token into .env as NOTION_TOKEN
  3. Share each database below with the integration
  4. Replace the placeholder database IDs in SOURCES with real ones

Note: handles up to 100 pages per database query. For larger sets,
extend with pagination via "start_cursor" in the request body.
"""
import os
import re
import sys
import requests
from datetime import datetime

TOKEN = os.environ.get("NOTION_TOKEN")
if not TOKEN:
    sys.exit("NOTION_TOKEN not set. Add it to your .env file.")

BRAIN = os.path.expanduser("~/company-brain")
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Notion-Version": "2022-06-28",
    "Content-Type": "application/json",
}

# database_id -> destination subfolder (relative to BRAIN)
SOURCES = {
    "your-clients-database-id": "clients",
    "your-playbooks-database-id": "playbooks",
}


def slug(s):
    return re.sub(r"[^a-z0-9-]+", "-", s.lower()).strip("-") or "untitled"


def blocks_to_md(blocks):
    out = []
    for b in blocks:
        t = b.get("type")
        if not t or t not in b:
            continue
        rich = b[t].get("rich_text", [])
        text = "".join(r["plain_text"] for r in rich)
        line = {
            "heading_1": f"# {text}",
            "heading_2": f"## {text}",
            "heading_3": f"### {text}",
            "bulleted_list_item": f"- {text}",
            "numbered_list_item": f"1. {text}",
            "paragraph": text,
            "quote": f"> {text}",
            "code": f"```\n{text}\n```",
        }.get(t, "")
        if line:
            out.append(line)
    return "\n\n".join(out)


def main():
    synced = 0
    for db_id, folder in SOURCES.items():
        out_dir = f"{BRAIN}/{folder}"
        os.makedirs(out_dir, exist_ok=True)

        r = requests.post(
            f"https://api.notion.com/v1/databases/{db_id}/query",
            headers=HEADERS,
        )
        if r.status_code != 200:
            print(f"  ! Failed to query {db_id}: {r.status_code} {r.text[:200]}")
            continue

        for page in r.json().get("results", []):
            title_prop = next(
                (v for v in page["properties"].values() if v["type"] == "title"),
                None,
            )
            if not title_prop or not title_prop["title"]:
                title = "untitled"
            else:
                title = title_prop["title"][0]["plain_text"]

            blocks_r = requests.get(
                f"https://api.notion.com/v1/blocks/{page['id']}/children",
                headers=HEADERS,
            )
            blocks = blocks_r.json().get("results", [])

            md = (
                f"# {title}\n\n"
                f"_Synced from Notion on {datetime.now().date()}_\n\n"
                f"{blocks_to_md(blocks)}\n"
            )
            path = f"{out_dir}/{slug(title)}.md"
            with open(path, "w") as f:
                f.write(md)
            synced += 1

    print(f"Synced {synced} pages from Notion.")


if __name__ == "__main__":
    main()
