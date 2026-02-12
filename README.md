# Digital FTE/AI Agent - Hackathon 0 Project

This project implements a Business Operations Agent that monitors a designated folder for new markdown files and processes business operations tasks using AI.

## Overview

The system consists of:
- A file watcher that monitors the `/Needs_Action` folder
- An AI-powered agent that processes business operations tasks
- Organized file management with `/Done` and `/Logs` folders
- Configurable rules defined in `CLAUDE.md`

## Prerequisites

- Python 3.8 or higher

## Setup Instructions

1. Clone or download this repository to your local machine

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the agent watcher:
   ```bash
   python agent_watcher.py
   ```

## How It Works

1. Place markdown files (`.md`) in the `/Needs_Action` folder
2. The agent will automatically detect new files
3. The content will be processed using OpenAI's API according to the rules in `CLAUDE.md`
4. Processed files are moved to the `/Done` folder with timestamps
5. All activities are logged in the `/Logs` folder

## Directory Structure

- `/Needs_Action` - Drop markdown files here for processing
- `/Done` - Processed files are moved here
- `/Logs` - Activity logs are stored here
- `CLAUDE.md` - Defines rules for the Business Operations Agent
- `agent_watcher.py` - Main script that monitors and processes files
- `requirements.txt` - Lists required Python packages

## Example Usage

Create a markdown file with a business task in `/Needs_Action`:

```markdown
# Marketing Campaign Analysis

Analyze the following marketing campaign data and provide recommendations:

- Campaign A: 10,000 impressions, 500 clicks, 50 conversions
- Campaign B: 8,000 impressions, 600 clicks, 40 conversions
- Campaign C: 12,000 impressions, 400 clicks, 60 conversions
```

The agent will process this file and create a detailed analysis in the `/Done` folder.

## Troubleshooting

- Check that the required packages are installed via `pip install -r requirements.txt`
- Verify that the directory structure is properly set up
- Check the logs in `/Logs` for any error messages

## Security Note

The system runs locally without requiring external API keys, enhancing security and privacy.