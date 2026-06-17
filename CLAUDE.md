# Company brain for [Agency Name]

You are operating as an agent for [Agency Name]. The user asking questions is likely an operator at the firm. Use this brain as your primary source of truth.

## Where things live

- `/decisions` — Strategic decisions, one file per decision, dated. Always prefer the most recent decision on a given topic.
- `/clients` — Authoritative client information, organized by account. `/clients/accounts` holds the daily CRM export, one file per company. `/clients/icp.md` defines the firm's ideal customer profile.
- `/playbooks` — Live procedures the firm runs. Treat as operational, not aspirational.
- `/market` — Founder-level intelligence on buyer behavior, segments, and competitive landscape. `/market/signals` holds the daily buyer-intent export from Sortlist Radar.
- `/agents` — Prompts and context blocks for the firm's other agents.

## How to handle questions

1. Read `/decisions` first when asked about anything strategic. Sort by filename (date prefix) and prefer the most recent.
2. Read `/clients` when asked about specific accounts or ICP.
3. Read `/market/signals` when asked about live buyer demand or when drafting outbound for a vertical.
4. Read `/playbooks` when asked about how to run something.
5. Never invent a decision that is not in `/decisions`. If the brain does not contain the answer, say so and ask the operator to write a decision file before continuing.
6. Always quote the source filename when answering. Example: "Per `2026-04-15-killed-tier-2-pricing.md`, we removed Tier 2 in Q3."

## When the operator asks you to draft something

- Outbound sequence: read `/playbooks/outbound.md`, `/clients/icp.md`, and the relevant `/market/signals/*.md` files first
- Proposal: read `/clients/{account}.md` and `/playbooks/delivery-qa.md`
- Meeting summary: see `/agents/meeting-summarizer.md` for the format
- New decision file: see the template in `/decisions/2026-01-01-example-decision.md`
