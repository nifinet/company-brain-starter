# Outbound Playbook

This is the live version of how the firm runs outbound. Updated when the senior operators change something. Used by both the team and the outbound agent.

## Channels

1. Email (Overloop) — primary
2. LinkedIn (manual + signals from Radar) — secondary
3. Phone — only for warm signals

## Sequence shape (Overloop)

| Step | Day | Channel | Notes |
|------|-----|---------|-------|
| 1 | 0 | Email | First-touch, signal-anchored in line 1 |
| 2 | 3 | Email | Follow-up with value drop |
| 3 | 7 | LinkedIn | Connection request, no pitch |
| 4 | 14 | Email | Soft break-up |

## Signal triggers (Sortlist Radar feeding Overloop)

When `/market/signals` shows one of these patterns, push the account into the relevant Overloop list:

- Hiring intent (Head of Growth, VP Sales) → "leadership-change" list
- Tooling intent (search for outbound / AI agency stack) → "tooling-eval" list
- Service intent (search for marketing agency in our segment) → "buyer-intent" list

## What to never do

- Send a sequence without a signal anchor in the first line
- Use `{{firstName}}` or any merge field that looks merged in the output
- Send more than one sequence to the same account in a 30-day window
- Ship a new sequence variation without copying it into this playbook first

## Where the agent reads from

The outbound writer agent (`/agents/outbound-writer.md`) reads this file plus `/clients/icp.md` and `/market/signals` before drafting any sequence.
