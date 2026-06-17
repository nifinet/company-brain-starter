# Delivery QA Playbook

Quality bar for everything the firm ships to clients. Live document.

## Before anything leaves the firm

- Read the relevant `/clients/{account}.md` file
- Cross-check the deliverable against `/clients/icp.md` voice rules
- Run the AI-pattern grep on any written copy:
  - No em dashes in client-facing content
  - No "it's not X, it's Y" construction
  - No fragment stacks
  - No banned openers ("In the ever-evolving", "Let that sink in", "Here's the thing")
- Confirm the file is named with the client + date

## Sign-off chain

- Strategy artifacts (positioning, ICP, channel plan): account lead → senior operator → client
- Campaign creative (cold email, ads, LinkedIn copy): account lead → client (senior operator spot-checks weekly)
- Reports and dashboards: account lead, no second sign-off

## When something breaks in production

- Acknowledge to the client within 2 business hours
- Write a decision file in `/decisions` describing what broke and what the fix is
- Update the relevant playbook so it cannot break the same way again
