<div align="center">

# 🧠 Company Brain Starter

### Make your agency readable by AI agents. Two free tools, one folder, about two hours.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![Built for Claude Code](https://img.shields.io/badge/Built_for-Claude_Code-D97757?style=flat-square)](https://claude.ai/code)
[![Editor: Obsidian](https://img.shields.io/badge/Editor-Obsidian-7C3AED?style=flat-square)](https://obsidian.md)
[![Sync sources: 4](https://img.shields.io/badge/Sync_sources-Notion_·_Slack_·_Your_CRM_·_Radar-22C55E?style=flat-square)]()
[![Status: Production-ready](https://img.shields.io/badge/Status-Production--ready-3B82F6?style=flat-square)]()

A folder of markdown your team writes and your AI agents read.
Plain text. Git-versioned. Zero proprietary platforms. Free forever.

[Quick start](#-quick-start) · [Architecture](#-architecture) · [Syncs](#-the-four-syncs) · [FAQ](#-faq) · [Article](#-the-companion-article)

</div>

---

## 📚 Table of contents

- [What this is](#-what-this-is)
- [What you get](#-what-you-get)
- [Architecture](#-architecture)
- [Quick start](#-quick-start)
- [Prerequisites](#-prerequisites)
- [Folder layout](#-folder-layout)
- [What good looks like](#-what-good-looks-like)
- [The four syncs](#-the-four-syncs)
  - [Notion](#1-notion--clients--playbooks)
  - [Slack](#2-slack--decisions)
  - [Your CRM](#3-your-crm--clientsaccounts)
  - [Sortlist Radar](#4-sortlist-radar--marketsignals)
- [Running Claude Code on the brain](#-running-claude-code-on-the-brain)
- [The daily operating rhythm](#-the-daily-operating-rhythm)
- [Common failure modes](#-common-failure-modes)
- [If you are not technical](#-if-you-are-not-technical)
- [Security and privacy](#-security-and-privacy)
- [FAQ](#-faq)
- [Roadmap](#-roadmap)
- [The companion article](#-the-companion-article)
- [Credits](#-credits)
- [License](#-license)

---

## 🎯 What this is

Your agency's institutional knowledge lives in six places: strategic decisions in someone's head, client truth in your CRM, playbooks in Notion, founder-level market intelligence written down nowhere, agent prompts in a chat history that disappeared yesterday, and Slack threads that scroll off after a week. None of it is readable by an AI agent.

You can fix that with two free tools.

**Obsidian** is a markdown editor. You install it on your machine and write decisions, playbooks, and ICPs into a folder. Free for personal use.

**Claude Code** is Anthropic's CLI. You install it on your machine and tell it what you want. It reads the same folder Obsidian writes to, finds the answer, and quotes the source file.

The two tools share one thing: a folder of markdown files on your disk. What your team writes in Obsidian, your agents read in Claude Code. Same artifact. Two readers.

This repo is the folder, pre-built. Five top-level buckets, a `CLAUDE.md` index that teaches the agent your firm's epistemology, four sync scripts that pipe Notion, Slack, your CRM, and Sortlist Radar into the brain on a schedule, a `setup.sh` that bootstraps everything in one command, and sample content in every folder.

The CRM sync ships with a working Hubspot implementation. To use a different CRM (Pipedrive, Salesforce, Folk, Attio, Close, Copper, Zoho, ActiveCampaign, or in-house), edit three marked sections of `scripts/sync_crm.py`. The skill pattern stays the same.

The rest of this README walks through the install, the first query end to end, and how the four syncs keep the brain current without anyone touching it.

---

## ✨ What you get

| Capability | How it works |
|---|---|
| 🗂️ **Pre-built folder structure** | Five top-level buckets a marketplace CEO actually cares about: decisions, clients, playbooks, market intelligence, agent prompts |
| 📑 **CLAUDE.md template** | Teaches Claude Code the firm's epistemology so it answers from sources, never from imagination |
| 🔄 **Four sync scripts** | Pipe Notion, Slack, your CRM, and Sortlist Radar into the brain on a schedule |
| 🔌 **CRM-agnostic** | Ships with a working Hubspot example. Drop-in adapters described for Pipedrive, Salesforce, Folk, Attio, Close, Copper, Zoho |
| ⏰ **Cron-ready** | One paste into `crontab -e` and your brain stays current forever |
| 🎬 **One-command setup** | `./setup.sh` checks prerequisites, installs Python deps, installs Claude Code, initializes git, drops a `.env` |
| 📝 **Sample content** | Example decision file, ICP template, three playbook templates, three agent prompts, buyer-language template |
| 🔐 **Git-versioned** | Every change auditable. Auto-commit cron line included |
| 🌐 **Cross-platform** | Mac, Linux, Windows (via WSL or Git for Windows) |

---

## 🏗 Architecture

```mermaid
flowchart TD
    subgraph Sources["📥 External sources"]
        N[Notion pages]
        S[Slack #leadership-decisions]
        H[Your CRM<br/>Hubspot · Pipedrive · Salesforce · Folk · Attio · Close]
        R[Sortlist Radar CSV]
    end

    subgraph Sync["⚙️ Sync scripts (cron)"]
        SN[sync_notion.py]
        SS[sync_slack.py]
        SH[sync_crm.py]
        SR[sync_radar.py]
    end

    subgraph Vault["📂 ~/company-brain (Obsidian vault + git repo)"]
        D[/decisions/]
        C[/clients/]
        P[/playbooks/]
        M[/market/]
        A[/agents/]
        CM[CLAUDE.md]
    end

    subgraph Interfaces["🖥 Interfaces"]
        OB[Obsidian<br/>human writing]
        CC[Claude Code<br/>agent runtime]
    end

    N --> SN --> Vault
    S --> SS --> Vault
    H --> SH --> Vault
    R --> SR --> Vault

    OB <--> Vault
    Vault --> CC
    CC --> Answers[💡 Operator queries answered with source citations]
```

Three things to internalize:

1. **The folder is the asset.** Obsidian, Claude Code, and the SaaS tools above are replaceable.
2. **Markdown is the substrate.** Plain text in git outlives every vendor you pay today.
3. **`CLAUDE.md` is the index.** Without it, Claude reads a pile of documents and guesses what matters. With it, Claude knows the firm's epistemology.

---

## ⚡ Quick start

```bash
git clone https://github.com/thoughtpilot99/company-brain-starter.git company-brain
cd company-brain
./setup.sh
```

`setup.sh` will:

- ✅ Check that `git`, `python3`, and `npm` are installed
- ✅ Install the one Python dependency (`requests`)
- ✅ Install Claude Code globally via `npm`
- ✅ Initialize the git repo
- ✅ Copy `.env.example` to `.env`

Then complete these six steps:

1. **Edit `.env`** and fill in your Notion, Slack, and CRM API tokens
2. **Open `scripts/sync_notion.py`** and set your database IDs in the `SOURCES` dict
3. **Open `scripts/sync_slack.py`** and set your `#leadership-decisions` channel ID
4. **Open `scripts/sync_crm.py`** and (if not using Hubspot) edit the three marked sections for your CRM
5. **Open `CLAUDE.md`** and replace `[Agency Name]` with your firm name
6. **Run `crontab -e`** and paste the schedule from `scripts/crontab.example`

You now have a working company brain that updates every night without anyone touching it.

---

## 🔧 Prerequisites

| Tool | Purpose | Required version |
|---|---|---|
| **Git** | Version control for the brain | Any modern version |
| **Python 3** | Sync scripts | 3.9 or newer |
| **Node.js + npm** | Installing Claude Code | Node 18 or newer |
| **Claude.ai account** | So Claude Code can run | Pro or Max plan, or API credits |
| **Obsidian** *(optional but recommended)* | A clean UI for writing markdown | Free |

### One-line installs

**Mac** (Homebrew):

```bash
brew install git node python && brew install --cask obsidian
```

**Linux** (Debian / Ubuntu):

```bash
sudo apt update && sudo apt install -y git nodejs npm python3 python3-pip
```

**Windows:**
Install [Git for Windows](https://git-scm.com/download/win), [Node.js](https://nodejs.org), [Python](https://python.org). All three include installers. Use Git for Windows's bash shell for the commands in this README.

---

## 📂 Folder layout

```
company-brain/
├── 📄 CLAUDE.md                    # The index Claude reads first
├── 📁 decisions/                   # One file per strategic decision, dated
│   └── 2026-01-01-example-decision.md
├── 📁 clients/
│   ├── 📄 icp.md                   # Your ideal customer profile
│   └── 📁 accounts/                # Daily CRM export, one file per company
├── 📁 playbooks/                   # Live procedures the firm runs
│   ├── 📄 outbound.md              # Outbound sequence (with Overloop notes)
│   ├── 📄 onboarding.md            # New-client onboarding flow
│   └── 📄 delivery-qa.md           # QA bar for everything that ships
├── 📁 market/
│   ├── 📄 buyer-language.md        # Founder-level intelligence on buyer behavior
│   └── 📁 signals/                 # Daily Radar export
│       └── 📁 _inbox/              # Drop Radar CSVs here, the script converts them
├── 📁 agents/                      # Prompts and context blocks
│   ├── 📄 outbound-writer.md       # The outbound agent's brief
│   ├── 📄 meeting-summarizer.md    # The meeting-notes agent
│   └── 📄 proposal-drafter.md      # The proposal-drafting agent
└── 📁 scripts/
    ├── 🐍 sync_notion.py
    ├── 🐍 sync_slack.py
    ├── 🐍 sync_crm.py              # Ships with a Hubspot example; adapt for any CRM
    ├── 🐍 sync_radar.py
    ├── 📄 requirements.txt
    └── 📄 crontab.example
```

Each folder's name is part of the prompt. `CLAUDE.md` tells the agent how to navigate them.

---

## 📝 What good looks like

### A decision file

```markdown
# Killed Tier 2 pricing

Date: 2026-04-15
In the room: CEO, Head of Pricing, Head of Growth

## Context
Tier 2 was our €5K/mo offer between starter and enterprise. It accounted
for a small slice of revenue but a large share of support hours.

## Decision
Remove Tier 2 from the pricing page. Migrate existing Tier 2 clients to
either Starter (auto-downgrade) or Enterprise (consultative upgrade)
over Q3.

## Reasoning
Tier 2 attracts buyers who want enterprise features at starter prices.
Our delivery margin on these accounts is negative when support is
loaded in.

## Would change this if
A Tier 2 packaging emerged that bundled fewer custom features and
shipped with self-serve onboarding.
```

**Why this format works:**
- The filename includes the date, so Claude sorts chronologically with one glance
- "In the room" is institutional memory you'd otherwise lose
- "Would change this if" turns a decision into a future-aware artifact, not a frozen record

### A CLAUDE.md

```markdown
# Company brain for [Agency Name]

You are operating as an agent for [Agency Name]. The user asking
questions is likely an operator at the firm. Use this brain as
your primary source of truth.

## Where things live

- /decisions — Strategic decisions, one file per decision, dated.
  Always prefer the most recent decision on a given topic.
- /clients — Authoritative client information, organized by account.
- /playbooks — Live procedures the firm runs.
- /market — Founder-level intelligence on buyer behavior.
- /agents — Prompts and context blocks for the firm's agents.

## How to handle questions

1. Read /decisions first when asked about anything strategic.
2. Read /clients second when asked about specific accounts.
3. Read /market/signals when drafting outbound for a vertical.
4. Never invent a decision that is not in /decisions.
5. Always quote the source filename when answering.
```

---

## 🔄 The four syncs

The brain dies the moment it stops being updated. Four small scripts handle the upkeep so nobody has to remember.

### 1. Notion → `/clients` + `/playbooks`

**Frequency:** nightly · **File:** `scripts/sync_notion.py`

<details>
<summary><strong>Setup steps</strong></summary>

1. Go to [notion.so/my-integrations](https://notion.so/my-integrations) and create an internal integration
2. Copy the integration token into `.env` as `NOTION_TOKEN`
3. In Notion, share each database you want to export with the integration (Open database → `…` menu → Add connection)
4. Open `scripts/sync_notion.py` and add the database IDs to the `SOURCES` dict
5. Test with `python3 scripts/sync_notion.py`

```python
SOURCES = {
    "your-clients-database-id": "clients",
    "your-playbooks-database-id": "playbooks",
}
```

</details>

<details>
<summary><strong>What it does</strong></summary>

- Queries each Notion database
- Converts each page's blocks to markdown (heading 1/2/3, bullets, numbered lists, paragraphs, quotes, code blocks)
- Writes one markdown file per page into the destination subfolder
- Adds a sync timestamp at the top of each file

Pagination handles up to 100 pages per database query. For larger sets, extend with `start_cursor` in the request body.

</details>

### 2. Slack → `/decisions`

**Frequency:** weekly · **File:** `scripts/sync_slack.py`

<details>
<summary><strong>Setup steps</strong></summary>

1. Go to [api.slack.com/apps](https://api.slack.com/apps) and create a new app
2. Add scopes: `channels:history` (public channels) AND `groups:history` (private channels)
3. Install the app to your workspace
4. Invite the bot into your `#leadership-decisions` channel: `/invite @your-bot-name`
5. Copy the bot token (starts with `xoxb-`) into `.env` as `SLACK_BOT_TOKEN`
6. Set `CHANNEL` in `scripts/sync_slack.py` to your channel ID (right-click channel → View channel details → bottom of pane)
7. Test with `python3 scripts/sync_slack.py`

</details>

<details>
<summary><strong>What it does</strong></summary>

- Pulls the last 200 messages from the channel
- Filters out system messages and one-liners (under 40 characters)
- Writes each substantial message as a dated markdown file
- **Never overwrites existing files** — operator edits are safe

The convention: whoever runs each leadership meeting drops the decision into the channel with a clear title line. The operator cleans up the file in `/decisions` before end of week.

</details>

### 3. Your CRM → `/clients/accounts`

**Frequency:** daily · **File:** `scripts/sync_crm.py`

Works with **any CRM** that exposes a list-companies (or list-accounts) HTTP API. Ships with a working **Hubspot** implementation. Drop-in adapters are described inline for Pipedrive, Salesforce, Folk, Attio, Close, Copper, Zoho, ActiveCampaign, or any in-house CRM.

<details>
<summary><strong>Setup steps</strong></summary>

1. Get an API token from your CRM provider:
   - **Hubspot:** Settings → Integrations → Private Apps → Create → `crm.objects.companies.read` scope
   - **Pipedrive:** Personal preferences → API → personal API token
   - **Salesforce:** Setup → Apps → Connected Apps → OAuth flow → access token
   - **Folk / Attio / Close:** Settings → API → personal token
2. Copy the token into `.env` as `CRM_API_TOKEN`
3. Open `scripts/sync_crm.py`. The default file works as-is for Hubspot. For any other CRM, edit the three marked sections:
   - `CRM_API_BASE` (the API endpoint)
   - `HEADERS` (auth pattern)
   - `PROPS` and the property-parsing block (field names, response shape)
4. Test with `python3 scripts/sync_crm.py`

</details>

<details>
<summary><strong>What it does</strong></summary>

Exports every company/account record into one markdown file per account at `/clients/accounts/{slug}.md`. The default Hubspot example pulls these company-level fields:

`name` · `domain` · `industry` · `annualrevenue` · `numberofemployees` · `lifecyclestage` · `hubspot_owner_id` · `notes_last_updated` · `createdate`

Each markdown file is small enough to commit to git daily, giving you a full audit trail of how every account changed over time. Adapters for other CRMs use their respective default field names.

</details>

### 4. Sortlist Radar → `/market/signals`

**Frequency:** daily · **File:** `scripts/sync_radar.py`

<details>
<summary><strong>Setup steps</strong></summary>

1. Log in to [radar.sortlist.com](https://radar.sortlist.com) and export daily signals as CSV
2. Drop the CSV into `market/signals/_inbox/`
3. The script converts each row into one markdown file and clears the inbox
4. Adjust the column-name lookups in `scripts/sync_radar.py` to match your export schema

</details>

<details>
<summary><strong>What it does</strong></summary>

Reads every CSV in `market/signals/_inbox/`, converts each row into one markdown file in `market/signals/`, then deletes the processed CSV. The outbound agent reads `/market/signals` before drafting anything, and stops pushing sequences into segments where no real demand is showing up that week.

</details>

### Schedule everything with cron

Run `crontab -e` and paste from `scripts/crontab.example`. The `python3` calls rely on your `PATH`, which works whether your Python lives at `/usr/bin/python3` (system) or `/opt/homebrew/bin/python3` (Apple Silicon via Homebrew):

```cron
# Notion nightly at 02:00
0 2 * * * cd ~/company-brain && python3 scripts/sync_notion.py >> .sync.log 2>&1

# Slack weekly on Sunday at 03:00
0 3 * * 0 cd ~/company-brain && python3 scripts/sync_slack.py >> .sync.log 2>&1

# CRM daily at 04:00
0 4 * * * cd ~/company-brain && python3 scripts/sync_crm.py >> .sync.log 2>&1

# Radar daily at 04:15
15 4 * * * cd ~/company-brain && python3 scripts/sync_radar.py >> .sync.log 2>&1

# Auto-commit the brain at 05:00 (no-op if nothing changed)
0 5 * * * cd ~/company-brain && git add -A && (git diff --cached --quiet || git commit -m "auto-sync $(date +\%F)") >> .sync.log 2>&1
```

On Windows, use Task Scheduler with the same intervals.

---

## 🤖 Running Claude Code on the brain

```bash
cd ~/company-brain
claude
```

Claude Code launches and automatically picks up the `CLAUDE.md` at the root. Ask a real question.

### Example: strategic question

> *What did we decide about the financial services vertical last quarter, and who was driving it?*

Claude reads `/decisions`, sorted by date. The files that match get pulled in. A few seconds later you get a summary that quotes each file, names the operator on each, and points you at the source filename. The operator gets the right answer in the time it takes to make coffee.

### Example: end-to-end outbound drafting

> *Pull the buyer-intent signals from the last seven days, match them against our ICP files, and draft a starter sequence for the top three accounts.*

The agent reads `/market/signals`, cross-references `/clients/icp.md`, opens the relevant `/playbooks/outbound.md` template, and produces a sequence the operator can drop straight into Overloop. End-to-end, the brain feeds the outbound layer.

### Example: onboarding a new operator

> *I'm new to the firm. Give me a 30-minute orientation on our ICP, our outbound philosophy, and the three biggest decisions we've made in the last six months.*

Claude reads `/clients/icp.md`, `/playbooks/outbound.md`, and the three most recent files in `/decisions`. You walk away briefed, in minutes, without scheduling a single meeting.

---

## 🔁 The daily operating rhythm

A brain without a rhythm decays. Use this loose schedule:

| Cadence | Action | Owner |
|---|---|---|
| **Every leadership meeting** | One decision file written | Whoever ran the meeting |
| **Every closed-won / closed-lost** | One client file updated | Account lead |
| **Every Friday** | Clean up the Slack-decisions sync, sign off on what landed in `/decisions` | Operator |
| **Every Monday** | Skim the new Radar signals in `/market/signals`, flag the high-priority accounts | Outbound lead |
| **Every quarter** | Review `/playbooks` for drift from how the firm actually runs | Senior operator |
| **Continuously** | Git commit hygiene. The auto-commit cron line handles the rest | Cron |

If the writing lives outside the rhythm, the brain decays inside two months.

---

## ⚠️ Common failure modes

> **1. Starting the brain and never updating it.**
> The fix is to make updates part of the operating rhythm, not a separate task. Every leadership meeting ends with one decision file written. Every closed-won or closed-lost ends with one client file updated.

> **2. Stuffing confidential client data into the public vault.**
> The fix is to separate the public brain from a client-confidential vault, or to use git-encrypted subfolders for the sensitive parts. A second vault at `~/company-brain-confidential` mirrored to a private repo is the simplest version.

> **3. Treating the brain as a system of record.**
> The brain holds memory. Your CRM holds records. Confusing the two leaves you with a half-CRM nobody trusts and a brain too transactional to be useful. The CRM stays where it is. The brain reads the CRM, summarized, on a schedule.

> **4. Letting more than one operator write to a file without convention.**
> The fix is git. Branches, commits, pull requests on the brain repo when the team is large enough. For most agencies, simple commit hygiene is enough. The point is that every change is auditable.

---

## 🧑‍🍳 If you are not technical

You have two paths.

### Path 1: Hand it to your most technical operator

Everything they need is in this README. Setup takes about two hours from a clean machine.

### Path 2: Let Claude Code itself install it for you

Open Claude Code on your machine, paste this README into the first message, and say:

> *Set this up on my machine. Start with the prerequisites and walk me through each step. Stop and explain anything I should understand before running it.*

Claude Code will:
- Install Node.js and Python if they're missing
- Clone the repo
- Run `setup.sh`
- Walk you through getting your Notion, Slack, and CRM tokens
- Configure cron
- Run a first test query

This is the path most non-technical founders are now using to set up their first agent stack. It works.

---

## 🔐 Security and privacy

| Concern | Mitigation |
|---|---|
| **API tokens** | Stored in `.env`, ignored by git (`.gitignore` excludes it) |
| **Confidential client data** | Use a second vault `~/company-brain-confidential` with a private repo. Public vault stays sanitized |
| **PII in syncs** | The CRM sync exports only firmographic fields by default. Add contact-level properties only if you need them and your private repo is configured |
| **Token rotation** | Rotate all API tokens (Notion, Slack, CRM) every 90 days. Simply update `.env` |
| **Git auto-commits** | The auto-commit cron line will commit anything that lands in the vault. If you put sensitive data into the public vault by accident, the commit captures it. Review before pushing to a remote |
| **Public vs private remote** | The default repo is local-only. If you push to a GitHub remote, make it private unless you have a specific reason to share |

---

## ❓ FAQ

<details>
<summary><strong>Which CRMs are supported?</strong></summary>

Any CRM that exposes a list-companies (or list-accounts) HTTP API. The repo ships with a working Hubspot example. Drop-in adapter notes are described inline in `scripts/sync_crm.py` for Pipedrive, Salesforce, Folk, Attio, Close, Copper, Zoho, and ActiveCampaign.

To wire up a new CRM, edit three marked sections of the script: `CRM_API_BASE` (endpoint URL), `HEADERS` (auth pattern), and the property list + response parsing. The rest of the script (file naming, pagination, markdown output) stays identical.

</details>

<details>
<summary><strong>Why markdown and not a vector database?</strong></summary>

Vector databases are great for retrieval at scale. They are bad for human writing. The whole point of the brain is that the same artifact serves two readers: humans and agents. Markdown does both. Plain text in git is also durable across decades, which a vector database vendor cannot promise.

If you have a very large brain (millions of files), you eventually want to add a retrieval layer on top of markdown. But the markdown is still the source of truth.

</details>

<details>
<summary><strong>Why Obsidian and not another editor?</strong></summary>

Obsidian opens any folder as a vault. It is free, runs offline, supports plugins, and treats markdown as a first-class citizen. If you prefer Visual Studio Code, Logseq, or any other markdown editor, that works too. The folder is the asset. The editor is replaceable.

</details>

<details>
<summary><strong>Why Claude Code and not another agent?</strong></summary>

Claude Code reads the folder directly via the filesystem, picks up `CLAUDE.md` automatically, and answers with source citations. As of 2026, it has the best agent ergonomics for this pattern. If a better agent emerges, the brain stays the same. Point the new agent at the same folder. That is the entire migration.

</details>

<details>
<summary><strong>Can I use this with OpenAI Codex or another non-Claude agent?</strong></summary>

Yes. The folder layout, the `CLAUDE.md` index, and the sync scripts are agent-agnostic. Rename `CLAUDE.md` to whatever the agent reads (most agents accept a similar instructions file), and point the agent at the folder.

</details>

<details>
<summary><strong>How big can the brain get?</strong></summary>

In practice, an agency that writes one decision file per week, updates client files monthly, and runs the four syncs daily ends up with a few thousand markdown files within a year. Claude Code handles that easily. The cron auto-commit keeps git lean.

If you cross 100,000 files, add a retrieval layer (a small vector index over the folder) rather than splitting the brain. The folder is still the source.

</details>

<details>
<summary><strong>What if my agency does not use Notion / Slack / a supported CRM / Radar?</strong></summary>

Each sync is independent. Use only the ones that apply. The folder structure and `CLAUDE.md` work without any sync at all — the brain just becomes a fully hand-curated knowledge base. The syncs make it easier to keep current, but they are not required.

To add a new sync (Linear, Airtable, Granola, Gong, etc.), copy one of the existing scripts and adapt it. The pattern is always: read source, transform to markdown, write to the right subfolder.

</details>

<details>
<summary><strong>How do I share the brain with the team?</strong></summary>

Push the folder to a private git remote (GitHub, GitLab, Gitea). Everyone clones it. Pulls happen on a schedule. Commits go through PRs once the team is large enough.

For real-time collaboration, Obsidian Sync ($) or a self-hosted alternative (Syncthing, Resilio) works. Or just rely on git pulls every few hours — most decisions are not that time-sensitive.

</details>

<details>
<summary><strong>What about confidential client data?</strong></summary>

Run two vaults:

- `~/company-brain` — public-ish, all the firm-level knowledge
- `~/company-brain-confidential` — anything that names a client, contains pricing details, or is under NDA

Both are git repos. The confidential one points at a private remote. Claude Code can be pointed at either, depending on the question.

</details>

<details>
<summary><strong>Can I see what Claude is reading?</strong></summary>

Yes. Claude Code shows the files it opens during each query. You can verify exactly which decisions, ICP files, and playbooks went into a given answer. The audit trail also lives in git — every change is a commit.

</details>

<details>
<summary><strong>How is this different from a knowledge wiki?</strong></summary>

A wiki is for humans. The brain is for humans AND agents, in the same artifact. The wiki you have today is probably stale, scattered across pages nobody can find, and unreadable by any agent. The brain is the same content, restructured so both readers can use it.

</details>

<details>
<summary><strong>What does the engagement-gate giveaway promise mean?</strong></summary>

The companion X article ([linked below](#-the-companion-article)) offers this repo as a giveaway. Readers who like, repost, comment **BRAIN**, and follow [@nifinet](https://twitter.com/nifinet) get the GitHub link DM'd to them. The repo itself is public — anyone can clone it. The gate is just an attention mechanism for the article.

</details>

---

## 🗺 Roadmap

Things that would make the brain richer over time. Contributions welcome.

- [ ] **Linear sync** — engineering decisions and shipped features auto-export to `/decisions/engineering`
- [ ] **Granola / Gong / Fathom sync** — call transcripts auto-summarize into `/clients/{account}.md`
- [ ] **Additional CRM adapters** — drop-in `sync_crm_pipedrive.py`, `sync_crm_salesforce.py`, `sync_crm_folk.py` reference implementations
- [ ] **Sample analytics dashboard** — read-only HTML view of the brain's growth and most-referenced files
- [ ] **Multi-agent example** — a worked example with three agents (outbound, summarizer, proposal-drafter) running off the same brain
- [ ] **Encrypted-subfolder helper** — a `make encrypt-confidential` target that git-encrypts the confidential vault
- [ ] **Brain health check** — a script that flags files older than 90 days, orphaned files, and missing decisions on hot topics

---

## 📰 The companion article

This repo pairs with an X article by [Nicolas Finet](https://twitter.com/nifinet) (CEO of Sortlist):

**The complete Obsidian + Claude Code setup for your agency's company brain**
*Two hours of work. Compounds for years.*

The article walks through the architecture and the why. This repo gives you the how — every script, every template, every cron line. Together they are a complete operating manual.

> *"The agencies that write things down compound. The ones still keeping their brain in a founder's head will lose to the ones that did the work."*

---

## 🙏 Credits

Built on:

- **[Obsidian](https://obsidian.md)** — markdown-first editor by Erica Xu and Shida Li
- **[Claude Code](https://claude.ai/code)** — agent runtime by Anthropic
- **[Notion](https://notion.so)** and **[Slack](https://slack.com)** — APIs that make the human-writing layer easy to sync
- **Any CRM with an HTTP API** — Hubspot, Pipedrive, Salesforce, Folk, Attio, Close, Copper, Zoho, ActiveCampaign, or your in-house system
- **[Sortlist Radar](https://radar.sortlist.com)** — buyer-intent signals on the agency marketplace

Companion article and engagement-gate giveaway by **Nicolas Finet**, CEO of [Sortlist](https://sortlist.com).

---

## 📜 License

MIT. Use it, fork it, modify it, ship it. No attribution required, but a star ⭐ or a quote tweet is appreciated.

---

<div align="center">

**Your next hire is a folder.**

[![Star on GitHub](https://img.shields.io/github/stars/thoughtpilot99/company-brain-starter?style=social)](https://github.com/thoughtpilot99/company-brain-starter)

*Built with 💙 for the agencies that write things down.*

</div>
