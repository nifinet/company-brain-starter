"""
CRM to markdown sync.

Exports your CRM's company records into /clients/accounts as one markdown
file per account, so an AI agent can read your CRM truth without hitting
the CRM API live.

Works with any CRM that exposes a list-companies (or list-accounts) HTTP
API: Hubspot, Pipedrive, Salesforce, Close, Folk, Attio, Copper, Zoho,
ActiveCampaign, or a custom in-house CRM.

The example below ships with a working Hubspot implementation. To use a
different CRM, edit the three marked sections: API base URL, auth header,
and property parsing. The rest of the script (file naming, pagination,
markdown output) stays the same.

Setup:
  1. Get your CRM's API token (private app, API key, OAuth client, etc.)
  2. Copy the token into .env as CRM_API_TOKEN
  3. Update the three marked sections below for your CRM
  4. Test with python3 scripts/sync_crm.py
"""
import os
import sys
import requests
from datetime import datetime

TOKEN = os.environ.get("CRM_API_TOKEN")
if not TOKEN:
    sys.exit("CRM_API_TOKEN not set. Add it to your .env file.")

BRAIN = os.path.expanduser("~/company-brain")
OUT = f"{BRAIN}/clients/accounts"
os.makedirs(OUT, exist_ok=True)


# === 1. Configure for your CRM ============================================
# The example below uses Hubspot. Replace these three values for your CRM.

CRM_API_BASE = "https://api.hubapi.com/crm/v3/objects/companies"
HEADERS = {"Authorization": f"Bearer {TOKEN}"}
PROPS = [
    "name", "domain", "industry", "annualrevenue", "numberofemployees",
    "lifecyclestage", "hubspot_owner_id", "notes_last_updated", "createdate",
]

# Drop-in alternatives (pick one and edit):
#
# Pipedrive (auth is a query param, not a header)
#   CRM_API_BASE = "https://api.pipedrive.com/v1/organizations"
#   HEADERS = {}  # Pipedrive auth goes in params below
#   PROPS = ["name", "address", "people_count", "owner_id"]
#
# Salesforce
#   CRM_API_BASE = "https://yourinstance.salesforce.com/services/data/v60.0/sobjects/Account"
#   HEADERS = {"Authorization": f"Bearer {TOKEN}"}
#   PROPS = ["Name", "Website", "Industry", "AnnualRevenue", "NumberOfEmployees"]
#
# Folk / Attio / Close / Copper: same shape — base URL, auth header, property list.


# === 2. Fetch and write ===================================================

def main():
    count = 0
    after = None
    while True:
        params = {"limit": 100, "properties": ",".join(PROPS)}
        if after:
            params["after"] = after

        r = requests.get(CRM_API_BASE, headers=HEADERS, params=params).json()

        for c in r.get("results", []):
            # === 3. Parse for your CRM ===================================
            # Hubspot nests fields under "properties". Most other CRMs
            # flatten them at the top level. Adjust this block.
            p = c.get("properties", c)
            name = p.get("name") or p.get("Name") or f"account-{c.get('id', 'unknown')}"
            slug = name.lower().replace(" ", "-").replace("/", "-")[:60]

            md = f"# {name}\n\n_Synced from CRM on {datetime.now().date()}_\n\n"
            for k in PROPS:
                if p.get(k):
                    label = k.replace("_", " ").title()
                    md += f"- **{label}**: {p[k]}\n"

            with open(f"{OUT}/{slug}.md", "w") as f:
                f.write(md)
            count += 1

        # Pagination. Hubspot uses paging.next.after. Adjust if your CRM
        # uses cursors, page numbers, or offset/limit.
        nxt = r.get("paging", {}).get("next")
        if not nxt:
            break
        after = nxt.get("after")

    print(f"Synced {count} accounts from CRM.")


if __name__ == "__main__":
    main()
