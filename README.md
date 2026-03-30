````markdown
# Startup Scout Agent

A lightweight CLI-first startup research agent for interview preparation, built with ConnectOnion and the OpenAI API.

## What it does

This agent helps you quickly understand a company, startup, or product before an interview.

It takes:

- a company name
- an optional public website URL
- an optional public GitHub repository URL

It returns a structured scouting brief with these sections:

1. One-line summary
2. What the company/product does
3. Product philosophy / worldview
4. Key differentiators
5. Risks / open questions
6. Interview talking points
7. Three smart questions to ask the founder

## Why this project uses ConnectOnion

This project demonstrates ConnectOnion in a simple and direct way:

- `Agent(...)` is used as the core runtime
- plain Python functions are attached as tools
- `agent.input(...)` is used for the main task flow
- `agent.auto_debug()` is available for debugging
- `host(agent)` is available for remote-callable mode when supported

## Current scope

This is a demo agent, not a full production research system.

Currently it supports:

- extracting visible text from a public webpage
- fetching a public GitHub README from common default locations
- generating a concise interview-prep brief from public materials

It does not currently support:

- authenticated websites
- private GitHub repositories
- JavaScript-heavy dynamic scraping
- multi-page crawling
- databases
- a frontend UI

## Project structure

```text
.
├── main.py
├── tools.py
├── prompts.py
├── requirements.txt
├── .env.example
└── README.md
````

## Requirements

* Python 3.11+
* OpenAI API key
* internet connection

## Setup

### 1. Clone the repository

GitHub: `https://github.com/BraxSim/Scout-Agent`

### 2. Create a virtual environment

Use your preferred Python virtual environment workflow.

### 3. Install dependencies

Install packages from `requirements.txt`.

### 4. Create your environment file

Copy `.env.example` to `.env`, then add your OpenAI API key.

Your `.env` file should contain:

`OPENAI_API_KEY=your_openai_api_key_here`

## Running the agent

### Normal mode

Run the main script normally.

You will be prompted for:

* company name
* website URL (optional)
* GitHub repository URL (optional)

### Debug mode

Run with:

`--debug`

This enables the ConnectOnion debugging flow so you can inspect how the agent behaves.

### Serve mode

Run with:

`--serve`

This attempts to expose the agent through ConnectOnion hosting.

Note:
Serve mode depends on the installed ConnectOnion version supporting `host`.

## Example input

* Company name: OpenAI
* Website URL: `https://openai.com`
* GitHub repo URL: `https://github.com/openai/openai-python`

## Example output shape

### 1. One-line summary

A concise description of the company in one sentence.

### 2. What the company/product does

A practical explanation of the core product, platform, or business.

### 3. Product philosophy / worldview

A short interpretation of how the company seems to think about the world, technology, or users.

### 4. Key differentiators

A list of meaningful differences versus more generic competitors or approaches.

### 5. Risks / open questions

Concerns, unknowns, tradeoffs, or missing information worth paying attention to.

### 6. Interview talking points

Useful points you could bring up in a founder, startup, or product conversation.

### 7. Three smart questions to ask the founder

Questions that show preparation, curiosity, and strategic thinking.

## Tools

### `fetch_website_text(url)`

Fetches visible text from a public webpage.

### `fetch_github_readme(repo_url)`

Fetches README content from a public GitHub repository.

### `normalize_inputs(...)`

Turns raw user input into a compact context block.

### `build_source_bundle(...)`

Combines user input, website text, and GitHub README text into one structured source bundle.

## Notes

* If `OPENAI_API_KEY` is missing, the script exits early with an error message.
* Website extraction is best-effort and may not work well on JavaScript-heavy websites.
* GitHub README fetching currently supports public repositories only.
* This repo is intended as a clean framework demo and practical interview-prep workflow.

## Credits

Built as a minimal ConnectOnion + OpenAI demo for startup scouting and interview preparation.

```


