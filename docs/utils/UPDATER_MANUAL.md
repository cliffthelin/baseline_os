# Documentation Updater Manual

## Overview
The **Documentation Updater** (`doc_updater.py`) is an automated tool designed to keep the local documentation archive in sync with upstream "Golden Sources" (Official Docs, Wikis, GitHub READMEs).

It fetches content from live URLs, compares it with your local files, and updates them if changes are detected, generating a `.diff` file for review.

## Quick Start
To check for updates and sync all documentation:

```bash
python3 docs/utils/doc_updater.py
```

## Configuration
The list of source URLs is maintained in the **Manifest File**:
- **File**: [`docs/utils/doc_sources.json`](file:///home/cane/Projects/BASELINE_OS/docs/utils/doc_sources.json)
- **Format**: JSON Key-Value pair.
  - `Key`: Local relative path (e.g., `docs/qemu/official_archive/RAW_invocation.html`)
  - `Value`: Remote Source URL (e.g., `https://qemu-project..../invocation.html`)

### Adding a New Source
1. **Open** `docs/utils/doc_sources.json`.
2. **Add** a line:
   ```json
   "docs/new_component/RAW_filename.html": "https://example.com/documentation.html"
   ```
3. **Run** the updater.

## Features
- **Smart Diffing**: If a file changes, the script overwrites the local copy but saves a `.diff` file alongside it (e.g., `RAW_foo.html.diff`). This allows you to track exactly what changed in the upstream documentation.
- **Anti-Blocking**: The script uses a browser-like `User-Agent` string to bypass 403 Forbidden errors common with documentation hosting sites like ReadTheDocs.
- **Auto-Creation**: If a target directory doesn't exist, it creates it automatically.

## Troubleshooting
- **HTTP 403/Forbidden**: The script already impersonates Chrome/Linux. If blocked, try updating the `User-Agent` string in `doc_updater.py`.
- **HTTP 308/Redirect Loops**: Some sites (like `nico.schottelius.org`) have misconfigured redirects. The script will report this; check the URL manually.
- **JSON Syntax Error**: Ensure `doc_sources.json` has valid JSON syntax (commas between items, no trailing comma on the last item).
