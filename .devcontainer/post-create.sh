#!/usr/bin/env bash
set -e

# Install SQLite so the vscode-sqlite extension can open databases
sudo apt-get update && sudo apt-get install -y sqlite3

# Install uv (https://docs.astral.sh/uv/getting-started/installation/)
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="${HOME}/.local/bin:${PATH}"

# Backend dependencies
cd backend && uv sync && cd ..

# Frontend dependencies
cd frontend && npm install
