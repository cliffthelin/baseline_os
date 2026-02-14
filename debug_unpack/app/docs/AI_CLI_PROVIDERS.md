# AI CLI Provider Documentation

> 📚 Official documentation archive for agentic AI CLI tools  
> Last Updated: 2026-02-05

---

## Table of Contents

1. [Gemini CLI](#gemini-cli)
2. [OpenCode](#opencode)
3. [Claude Code](#claude-code)
4. [GitHub Copilot CLI](#github-copilot-cli)
5. [Comparison Matrix](#comparison-matrix)

---

## Gemini CLI

**Package:** `@google/gemini-cli`  
**Version:** 0.27.0 (as of Feb 2026)  
**Source:** [npm](https://www.npmjs.com/package/@google/gemini-cli) | [GitHub](https://github.com/google/gemini-cli)  
**Docs:** <https://geminicli.com>

### Installation

```bash
# Requires Node.js 18+ (20+ recommended)
npm install -g @google/gemini-cli
```

### Authentication

1. **Google Account** - First run prompts for OAuth login
2. **API Key** - Set `GEMINI_API_KEY` environment variable
3. **Google Cloud** - For enterprise/higher limits

### CLI Flags

| Flag | Description |
|------|-------------|
| `-p, --prompt <text>` | Non-interactive single prompt |
| `-y, --yolo` | Auto-approve all tool calls (agentic mode) |
| `-r, --resume <id\|latest>` | Resume previous session |
| `--list-sessions` | List all saved sessions |
| `--delete-session <id>` | Delete a session |
| `-o, --output-format <fmt>` | Output format: `text`, `json`, `markdown` |
| `--sandbox` | Run in sandboxed mode |

### Usage Examples

```bash
# Interactive mode
gemini

# Single prompt (chat mode, text only)
gemini -p "Explain recursion" --output-format text

# Agentic mode (executes tools)
gemini -y -p "Create a Python flask app"

# Resume last session
gemini -r latest -p "Continue where we left off"

# Resume specific session
gemini -r 5 -p "Add tests to the app"
```

### Session Management

```bash
# List all sessions
gemini --list-sessions

# Output format:
#   1. Session title (time ago) [uuid]
#   2. Another session (2 hours ago) [uuid]

# Resume specific session by index
gemini -r 1 -p "continue"
```

### Features

- ✅ Agentic mode (tool execution)
- ✅ Chat mode (text only)
- ✅ Session persistence
- ✅ File read/write
- ✅ Shell command execution
- ✅ Web search
- ✅ MCP server support
- ✅ Extensions & hooks

---

## OpenCode

**Package:** `opencode` (Go binary)  
**Source:** [GitHub](https://github.com/opencode-ai/opencode)  
**Docs:** <https://opencode.ai/docs>  
**Stars:** 26,000+ (as of Oct 2025)

### Installation

```bash
# Via curl (Linux/macOS)
curl -fsSL https://opencode.ai/install.sh | bash

# Via Homebrew
brew install opencode

# Via npm
npm install -g opencode

# Via Go
go install github.com/opencode-ai/opencode@latest
```

### Configuration

OpenCode supports multiple AI providers via config:

```yaml
# ~/.config/opencode/config.yaml
provider: anthropic  # or openai, gemini, bedrock, groq, azure
model: claude-sonnet-4
api_key: ${ANTHROPIC_API_KEY}
```

### CLI Flags

| Flag | Description |
|------|-------------|
| `--non-interactive` | Non-interactive mode for scripting |
| `--model <name>` | Override configured model |
| `--provider <name>` | Override configured provider |
| `-c, --config <path>` | Custom config file |
| `--init` | Initialize project (creates AGENTS.md) |

### Usage Examples

```bash
# Interactive TUI mode
opencode

# Non-interactive prompt
echo "Create a REST API" | opencode --non-interactive

# Initialize project
opencode --init

# Use specific provider
opencode --provider anthropic --model claude-sonnet-4
```

### Features

- ✅ Multi-provider support (OpenAI, Anthropic, Gemini, Bedrock, Groq)
- ✅ Interactive TUI (Bubble Tea)
- ✅ Session management
- ✅ LSP integration
- ✅ Code-aware context
- ✅ Tool execution
- ✅ Privacy-first (local option)
- ✅ Docker support

---

## Claude Code

**Package:** `@anthropic/claude-code` (inferred)  
**Source:** Anthropic  
**Docs:** <https://claude.com/code> | <https://claudecli.org>

### Installation

```bash
# Via npm
npm install -g @anthropic/claude-code

# Or via Anthropic installer
curl -fsSL https://claude.ai/install-cli.sh | bash
```

### Authentication

Set the `ANTHROPIC_API_KEY` environment variable:

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

### CLI Flags

| Flag | Description |
|------|-------------|
| `--prompt <text>` | Single prompt mode |
| `--model <name>` | Model: `claude-sonnet-4.5`, `claude-opus-4.5` |
| `--non-interactive` | Scripting mode |
| `--approve-all` | Auto-approve all actions |
| `--project <path>` | Set project directory |
| `--image <path>` | Include image for multimodal input |

### Usage Examples

```bash
# Interactive mode
claude

# Single prompt
claude --prompt "Explain this error" --image error.png

# Agentic mode (auto-approve)
claude --approve-all --prompt "Fix all lint issues"

# With specific model
claude --model claude-opus-4.5 --prompt "Refactor for performance"
```

### Features

- ✅ Agentic coding
- ✅ Multimodal (images, PDFs)
- ✅ Git integration (commits, PRs)
- ✅ Codebase analysis
- ✅ Test generation
- ✅ Documentation generation
- ✅ Lint/merge conflict resolution
- ✅ VS Code/IntelliJ integration

---

## GitHub Copilot CLI

**Package:** `@github/copilot`  
**Version:** Public preview (Sep 2025)  
**Source:** [GitHub](https://github.com/github/copilot-cli)  
**Docs:** <https://docs.github.com/en/copilot/cli>

### Installation

```bash
# Via npm
npm install -g @github/copilot

# Via Homebrew (macOS/Linux)
brew install github-copilot-cli

# Via WinGet (Windows)
winget install GitHub.CopilotCLI
```

### Authentication

Requires active GitHub Copilot subscription (Individual, Business, or Enterprise).

```bash
# Login via GitHub OAuth
copilot auth login
```

### CLI Flags

| Flag | Description |
|------|-------------|
| `--prompt <text>` | Single prompt |
| `--approve` | Auto-approve actions |
| `--model <name>` | Model: `gpt-5`, `gpt-5-mini`, `claude-sonnet-4` |
| `--agent <name>` | Use specific agent: `explore`, `task`, `plan`, `code-review` |
| `--mcp-server <url>` | Custom MCP server |

### Usage Examples

```bash
# Interactive mode
copilot

# Single prompt
copilot --prompt "What does this codebase do?"

# Use specific agent
copilot --agent explore --prompt "Map the project structure"
copilot --agent plan --prompt "Add user authentication"
copilot --agent task --prompt "Run all tests"
copilot --agent code-review --prompt "Review my changes"

# Auto-approve mode
copilot --approve --prompt "Fix the failing test"
```

### Built-in Agents

| Agent | Purpose |
|-------|---------|
| `explore` | Fast codebase analysis and structure mapping |
| `task` | Run commands (tests, builds, scripts) |
| `plan` | Create implementation plans |
| `code-review` | Review code changes |

### Features

- ✅ GitHub integration (repos, issues, PRs)
- ✅ Agentic workflows
- ✅ MCP extensibility
- ✅ Built-in specialized agents
- ✅ Codebase navigation
- ✅ Multi-model support (GPT-5, Claude)
- ✅ Approval-based execution

---

## Comparison Matrix

| Feature | Gemini CLI | OpenCode | Claude Code | Copilot CLI |
|---------|------------|----------|-------------|-------------|
| **Vendor** | Google | Open Source | Anthropic | GitHub/Microsoft |
| **Install** | npm | curl/brew/npm/go | npm | npm/brew |
| **Auth** | Google/API Key | API Keys | Anthropic Key | GitHub OAuth |
| **Agentic** | ✅ `-y` flag | ✅ Default | ✅ `--approve-all` | ✅ `--approve` |
| **Sessions** | ✅ Full | ✅ Basic | ❓ Limited | ❓ Limited |
| **Multimodal** | ❌ | ❌ | ✅ Images/PDFs | ✅ Images |
| **Code Exec** | ✅ | ✅ | ✅ | ✅ |
| **Git Integ** | Basic | Basic | ✅ Full | ✅ Full (GitHub) |
| **MCP** | ✅ | ❌ | ❓ | ✅ |
| **Free Tier** | ✅ | ✅ (BYOK) | ❌ | ❌ |

---

## Environment Variables

```bash
# Gemini CLI
export GEMINI_API_KEY="your-key"

# OpenCode (supports multiple)
export OPENAI_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-ant-..."
export GOOGLE_API_KEY="..."

# Claude Code
export ANTHROPIC_API_KEY="sk-ant-..."

# Copilot CLI
# Uses GitHub OAuth (no env var needed)
```

---

## Non-Interactive Command Patterns

### Pattern: Single prompt with text output

```bash
# Gemini
gemini -p "prompt" --output-format text

# OpenCode
echo "prompt" | opencode --non-interactive

# Claude Code
claude --prompt "prompt" --non-interactive

# Copilot
copilot --prompt "prompt"
```

### Pattern: Agentic with auto-approve

```bash
# Gemini
gemini -y -p "prompt"

# OpenCode (default behavior)
echo "prompt" | opencode --non-interactive

# Claude Code
claude --approve-all --prompt "prompt"

# Copilot
copilot --approve --prompt "prompt"
```

---

*This documentation is maintained for the BASELINE_OS AI provider registry.*
