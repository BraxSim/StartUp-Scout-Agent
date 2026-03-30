
````markdown
# <div align="center">Startup Scout Agent</div>

<div align="center">

### Research any startup in minutes.  
### A lightweight ConnectOnion-powered agent for interview prep, founder discovery, and product scouting.

<br>

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-API-black)
![ConnectOnion](https://img.shields.io/badge/ConnectOnion-Agent_Framework-7c3aed)
![CLI](https://img.shields.io/badge/Interface-CLI-22c55e)
![Status](https://img.shields.io/badge/Status-Demo-orange)

</div>

---

<p align="center">
  <img src="./assets/hero.png" alt="Startup Scout Agent Banner" width="100%" />
</p>

<p align="center">
  <em>Replace the image above with a polished banner, screenshot, or product mockup.</em>
</p>

---

## Why this exists

Most interview prep is noisy, repetitive, and shallow.

**Startup Scout Agent** helps you quickly understand a company from its public surface area — website, GitHub, positioning, and implied product worldview — and turns that into an interview-ready brief.

Instead of manually skimming pages and trying to extract useful talking points, you get a structured output focused on:

- what the company actually does
- how it seems to think
- what makes it different
- what might be risky or unclear
- what you should ask in a real conversation

---

## Highlights

- **ConnectOnion-native agent design**  
  Uses `Agent(...)` as the runtime and plain Python functions as tools.

- **OpenAI-powered analysis**  
  Uses the OpenAI API as the reasoning layer.

- **Built for interview prep**  
  Outputs concise, actionable founder / startup talking points.

- **Simple tool architecture**  
  Public web text + GitHub README + structured synthesis.

- **Debuggable**  
  Supports `agent.auto_debug()` for inspection and iteration.

- **Remote-callable ready**  
  Can be hosted later through ConnectOnion-style agent serving.

---

## Demo

<p align="center">
  <img src="./assets/demo.gif" alt="Demo GIF" width="100%" />
</p>

<p align="center">
  <em>Add a short GIF here showing: run → input company → output brief.</em>
</p>

---

## Example output

```text
1. One-line summary
A concise description of the startup in one sentence.

2. What the company/product does
A practical explanation of the product, market, or infrastructure layer.

3. Product philosophy / worldview
A short interpretation of how the team seems to think about users, systems, or the future.

4. Key differentiators
A focused list of meaningful differences versus generic alternatives.

5. Risks / open questions
Things that feel unclear, fragile, over-claimed, or strategically important.

6. Interview talking points
Useful points worth bringing into a founder or team conversation.

7. Three smart questions to ask the founder
Questions that signal preparation, curiosity, and product judgment.
````

---

## Architecture

<p align="center">
  <img src="./assets/architecture.png" alt="Architecture Diagram" width="100%" />
</p>

### Flow

1. User provides a company name
2. Optional public sources are added:

   * website URL
   * GitHub repository URL
3. Tool functions gather source material
4. The agent builds a compact source bundle
5. OpenAI analyzes the bundle
6. The agent returns an interview-oriented startup brief

---

## Why ConnectOnion

This repo is intentionally designed to show **clear framework usage**, not a custom hand-rolled agent loop.

It demonstrates ConnectOnion through:

* `Agent(...)` as the core runtime
* plain Python functions attached as tools
* `agent.input(...)` for task execution
* `agent.auto_debug()` for debugging
* `host(agent)` as the path toward remote-callable agents

So this project is not just “using an LLM.”
It is structured as a real **tool-using agent**.

---

## Current toolset

### `fetch_website_text(url)`

Fetches visible text from a public webpage by:

* validating the URL
* requesting the page
* removing scripts, styles, and `noscript`
* extracting visible text
* normalizing whitespace
* trimming long content

### `fetch_github_readme(repo_url)`

Fetches README content from a public GitHub repository.

It currently tries common raw README locations such as:

* `main/README.md`
* `master/README.md`
* `main/README.rst`
* `master/README.rst`
* `main/README.txt`
* `master/README.txt`

### `normalize_inputs(...)`

Converts raw user input into a compact context block.

### `build_source_bundle(...)`

Combines:

* user inputs
* website text
* GitHub README text

into one structured bundle for analysis.

---

## Quickstart

### 1. Clone the repo

```bash
git clone https://github.com/BraxSim/Scout-Agent.git
cd Scout-Agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Copy `.env.example` to `.env` and fill in your OpenAI key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 5. Run

```bash
python main.py
```

---

## Modes

### Normal mode

Run the CLI and provide:

* company name
* optional website URL
* optional GitHub repo URL

### Debug mode

```bash
python main.py --debug
```

Use this to inspect tool usage and agent behavior.

### Serve mode

```bash
python main.py --serve
```

This is the path toward exposing the agent as a remotely callable service, depending on the installed ConnectOnion version.

---

## Project structure

```text
.
├── main.py
├── tools.py
├── prompts.py
├── requirements.txt
├── .env.example
├── README.md
└── assets/
    ├── hero.png
    ├── demo.gif
    └── architecture.png
```

---

## Limitations

Current limitations include:

* public websites only
* public GitHub repositories only
* no multi-page crawling
* no JavaScript-heavy scraping support
* no persistence layer
* no frontend UI yet

This repo is meant to be a **clean demo and strong foundation**, not an exhaustive research platform.

---

## Roadmap

* [ ] Improve GitHub README branch / file detection
* [ ] Add homepage auto-discovery
* [ ] Add markdown cleanup for README content
* [ ] Support structured JSON output mode
* [ ] Add tests for tool functions
* [ ] Add polished screenshots / GIFs
* [ ] Add hosted remote-callable demo version

---

## Design philosophy

> **Do one thing clearly, and make the framework usage obvious.**

This project favors:

* small scope
* clear output
* readable code
* minimal abstraction
* practical use cases
* obvious ConnectOnion integration

---

## Credits

Built as a minimal **ConnectOnion + OpenAI** demo for startup scouting and interview preparation.

```
