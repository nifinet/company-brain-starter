"""
Slack to markdown sync.

Reads the last 200 messages from a leadership-decisions channel and writes
each substantial message as a dated markdown file in /decisions.

Setup:
  1. Create a Slack app at https://api.slack.com/apps
  2. Add scopes: channels:history (public channels) AND groups:history (private channels)
  3. Install the app to your workspace
  4. Invite the bot into your #leadership-decisions channel
  5. Copy the bot token into .env as SLACK_BOT_TOKEN
  6. Replace CHANNEL below with your channel ID

This script never overwrites existing files, so operator edits are safe.
"""
import os
import re
import sys
import requests
from datetime import datetime

TOKEN = os.environ.get("SLACK_BOT_TOKEN")
if not TOKEN:
    sys.exit("SLACK_BOT_TOKEN not set. Add it to your .env file.")

CHANNEL = "C0123456789"  # replace with your #leadership-decisions channel ID
BRAIN = os.path.expanduser("~/company-brain")
OUT = f"{BRAIN}/decisions"
os.makedirs(OUT, exist_ok=True)


def slug(s):
    s = re.sub(r"[^a-z0-9-\s]+", "", s.lower())
    return re.sub(r"\s+", "-", s.strip())[:60] or "untitled"


def main():
    r = requests.get(
        "https://slack.com/api/conversations.history",
        headers={"Authorization": f"Bearer {TOKEN}"},
        params={"channel": CHANNEL, "limit": 200},
    ).json()

    if not r.get("ok"):
        sys.exit(f"Slack API error: {r.get('error', 'unknown')}")

    new_files = 0
    for msg in r.get("messages", []):
        if msg.get("subtype"):  # skip system messages
            continue
        text = msg.get("text", "").strip()
        if len(text) < 40:  # skip one-liners
            continue

        ts = datetime.fromtimestamp(float(msg["ts"]))
        first_line = text.split("\n")[0]
        fname = f"{ts.date()}-{slug(first_line)}.md"
        path = f"{OUT}/{fname}"

        if os.path.exists(path):
            continue  # never overwrite operator edits

        md = (
            f"# {first_line}\n\n"
            f"Date: {ts.date()}\n"
            f"Source: Slack #leadership-decisions\n\n"
            f"{text}\n"
        )
        with open(path, "w") as f:
            f.write(md)
        new_files += 1

    print(f"Synced {new_files} new decisions from Slack.")


if __name__ == "__main__":
    main()
