#!/usr/bin/env bash
set -e

echo "Setting up your company brain..."
echo ""

# Check prerequisites
missing=()
for cmd in git python3 npm; do
  command -v "$cmd" >/dev/null || missing+=("$cmd")
done

if [ ${#missing[@]} -gt 0 ]; then
  echo "Missing prerequisites: ${missing[*]}"
  echo ""
  echo "On Mac: brew install ${missing[*]}"
  echo "On Linux: install via apt, dnf, or your package manager"
  echo "On Windows: install Git for Windows, Node.js, and Python from their official sites"
  exit 1
fi

# Install Python deps
echo "Installing Python dependencies..."
python3 -m pip install -q -r scripts/requirements.txt

# Install Claude Code if missing
if ! command -v claude >/dev/null; then
  echo "Installing Claude Code..."
  npm install -g @anthropic-ai/claude-code
fi

# Initialize git
if [ ! -d .git ]; then
  echo "Initializing git repo..."
  git init -q
fi

# Set up env file
if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created .env. Fill in your API tokens before running the syncs."
fi

echo ""
echo "Setup complete."
echo ""
echo "Next steps:"
echo "  1. Edit .env with your Notion, Slack, and CRM API tokens"
echo "  2. Open scripts/sync_notion.py and set your database IDs"
echo "  3. Open scripts/sync_slack.py and set your channel ID"
echo "  4. Open CLAUDE.md and replace [Agency Name] with your firm name"
echo "  5. Run 'crontab -e' and paste from scripts/crontab.example"
echo "  6. Open this folder in Obsidian to write decisions and playbooks"
echo "  7. Run 'claude' here to start querying the brain"
