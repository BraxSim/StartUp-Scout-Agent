````markdown
# Startup Scout Agent

*A lightweight CLI-first startup research agent for interview preparation, built with ConnectOnion and the OpenAI API.*

Startup Scout Agent helps you quickly understand a company, startup, or product before an interview.  
Give it a company name, and optionally a public website URL or GitHub repository URL, and it returns a structured scouting brief you can use to prepare smarter conversations.

---

## Overview

This project is intentionally small, focused, and readable.

It is designed to demonstrate:

- **ConnectOnion** as the agent runtime
- **plain Python functions** as tools
- **OpenAI API** as the model layer
- a practical **interview-prep workflow**
- a path toward **remote-callable agent hosting**

Rather than trying to be a full research platform, this repo shows a clean, minimal example of an agent that does one thing well.

---

## What the agent does

The agent takes:

- a **company name** *(required)*
- a **website URL** *(optional)*
- a **GitHub repository URL** *(optional)*

It then produces a scouting brief with these seven sections:

1. **One-line summary**  
2. **What the company/product does**  
3. **Product philosophy / worldview**  
4. **Key differentiators**  
5. **Risks / open questions**  
6. **Interview talking points**  
7. **Three smart questions to ask the founder**

---

## Why this project demonstrates ConnectOnion

This repo uses ConnectOnion in a direct and recognizable way:

- `Agent(...)` is the core runtime
- plain Python functions are attached as **tools**
- `agent.input(...)` is used for the main task flow
- `agent.auto_debug()` is available for debugging
- `host(agent)` is available for remote-callable mode when supported

In other words, this project is not a hand-rolled custom loop pretending to be an agent.  
It uses the framework in the way the framework is meant to be used.

---

## Current scope

This is a **demo agent**, not a full production research system.

### Supported right now

- extracting visible text from a public webpage
- fetching a public GitHub README from common default locations
- producing a concise interview-prep brief from available public materials

### Not supported yet

- authenticated websites
- private GitHub repositories
- JavaScript-heavy dynamic scraping
- multi-page crawling
- persistent storage or databases
- a web frontend

---

## Repository structure

```text
.
├── main.py
├── tools.py
├── prompts.py
├── requirements.txt
├── .env.example
└── README.md
````

---

## Requirements

Before running the project, make sure you have:

* **Python 3.11+**
* an **OpenAI API key**
* an internet connection for:

  * fetching public website / GitHub content
  * sending model requests

---

## Setup

### 1. Clone the repository

**GitHub:**
`https://github.com/BraxSim/Scout-Agent`

Clone it locally and enter the folder.

### 2. Create a virtual environment

Use your preferred Python virtual environment workflow.

### 3. Install dependencies

Install all packages from `requirements.txt`.

### 4. Create your environment file

Copy `.env.example` to `.env`, then replace the placeholder value with your real OpenAI API key.

Your `.env` file should contain:

**OPENAI_API_KEY=your_openai_api_key_here**

---

## Running the agent

### Normal mode

Run the main script normally.

You will be prompted for:

* company name
* website URL *(optional)*
* GitHub repository URL *(optional)*

The agent will gather available public materials and return the seven-part scouting brief.

---

### Debug mode

Run the project with:

`--debug`

This enables the ConnectOnion debugging flow so you can inspect how the agent behaves.

Use this when you want to understand:

* how the agent thinks through the task
* when tools are called
* how outputs are formed

---

### Serve mode

Run the project with:

`--serve`

This attempts to expose the agent through ConnectOnion hosting.

#### Note

Serve mode depends on the installed ConnectOnion version supporting `host`.
If `host` is unavailable, the script should report that cleanly instead of crashing.

---

## Example usage

### Example input

* **Company name:** OpenAI
* **Website URL:** `https://openai.com`
* **GitHub repo URL:** `https://github.com/openai/openai-python`

### Example output shape

#### 1. One-line summary

A concise description of the company in one sentence.

#### 2. What the company/product does

A practical explanation of the core product, platform, or business.

#### 3. Product philosophy / worldview

A short interpretation of how the company seems to think about the world, technology, or users.

#### 4. Key differentiators

A list of meaningful differences versus more generic competitors or approaches.

#### 5. Risks / open questions

Concerns, unknowns, tradeoffs, or missing information worth paying attention to.

#### 6. Interview talking points

Useful points you could bring up in a founder, startup, or product conversation.

#### 7. Three smart questions to ask the founder

Questions that show preparation, curiosity, and strategic thinking.

---

## How the tools work

The current toolset is intentionally simple.

### `fetch_website_text(url)`

Fetches visible text from a public webpage.

It:

* validates the URL
* requests the page
* removes script / style / noscript content
* extracts visible text
* normalizes whitespace
* trims overly long content

---

### `fetch_github_readme(repo_url)`

Fetches README content from a public GitHub repository.

It currently tries common raw file locations such as:

* `main/README.md`
* `master/README.md`
* `main/README.rst`
* `master/README.rst`
* `main/README.txt`
* `master/README.txt`

This keeps the implementation simple while covering many public repos.

---

### `normalize_inputs(...)`

Turns raw user input into a compact, clean context block.

This helps the agent reason over:

* what was provided
* what is missing
* how to frame the task

---

### `build_source_bundle(...)`

Combines:

* user input
* website text
* GitHub README text

into one structured source bundle for the agent.

This is the main aggregation layer before final analysis.

---

## Notes and limitations

A few practical things to know:

* If `OPENAI_API_KEY` is missing, the script exits early with an error message.
* Website extraction is **best-effort** and may be weak on JavaScript-heavy websites.
* GitHub README fetching currently works only for **public repositories** and **common README file names**.
* Very long source texts are trimmed before being passed onward.
* This project is meant to show:

  * a clean ConnectOnion demo
  * a practical startup interview workflow
    not exhaustive web crawling or enterprise-grade research coverage.

---

## Suggested next improvements

Good next upgrades for this repo would be:

* improve GitHub README branch and file detection
* add optional company homepage auto-discovery
* support basic markdown cleanup for README content
* add structured JSON output mode
* add tests for tool functions
* pin and document a known-good ConnectOnion version
* upgrade and document the OpenAI SDK path if moving to a newer client version

---

## Design philosophy

This project follows a simple principle:

> **Do one thing clearly, and make the framework usage obvious.**

That means:

* small scope
* readable code
* minimal abstraction
* practical output
* easy local demo
* clear ConnectOnion usage

---

## Credits

Built as a minimal **ConnectOnion + OpenAI** demo for startup scouting and interview preparation.

````

```env
OPENAI_API_KEY=your_openai_api_key_here
````
