#!/bin/bash
set -e

# Define NVM directory
export NVM_DIR="$HOME/.nvm"

echo "🚀 Starting Agentic Gemini CLI Installation..."

# 1. Install NVM (if not present)
if [ -d "$NVM_DIR" ]; then
    echo "✅ NVM already installed."
else
    echo "⬇️ Installing NVM..."
    curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash
fi

# Load NVM
echo "🔄 Loading NVM environment..."
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"

# 2. Install Node.js (LTS)
echo "⬇️ Installing Node.js LTS..."
nvm install --lts
nvm use --lts

# 3. Install @google/gemini-cli
echo "⬇️ Installing @google/gemini-cli..."
npm install -g @google/gemini-cli

echo "✅ Installation Complete!"
echo "ℹ️  Version:"
gemini --version
