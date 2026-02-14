# AI Command Assistant Guide

Baseline OS includes an AI-powered terminal assistant to help you troubleshoot and repair your system.

## Features

### 1. Natural Language Commands
You can ask the AI to perform tasks in plain English.
*   "How do I fix the bootloader?"
*   "List all partitions larger than 100GB"
*   "Scan the disk for errors"

### 2. Context Awareness
The AI knows about your system's hardware, partitions, and logs.
*   Type `/context` in the Gemini CLI to attach current system logs to your session.

### 3. Safety First
The AI suggests commands, but YOU execute them. Review all suggestions carefully before running.

## Accessing the AI
1.  Go to the **Terminal** screen (Button `[9]`).
2.  Switch to the **AI Command Assist** tab.
3.  Click **Launch Gemini CLI**.
4.  Enter your Google Gemini API Key if prompted.

## Privacy Note
Your API Key is stored in memory for the session only. System logs are only sent to Google when you explicitly type `/context` or ask for help with logs attached.
