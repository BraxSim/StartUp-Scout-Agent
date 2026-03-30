
````markdown
<div align="center">

# Startup Scout Agent

### A lightweight startup research agent for interview preparation  
Built with **ConnectOnion** and the **OpenAI API**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-111111?style=for-the-badge&logo=openai&logoColor=white)
![ConnectOnion](https://img.shields.io/badge/ConnectOnion-Agent_Framework-7C3AED?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Demo-F59E0B?style=for-the-badge)
![Interface](https://img.shields.io/badge/Interface-CLI-22C55E?style=for-the-badge)

</div>

---

> [!NOTE]
> **Startup Scout Agent** helps you quickly understand a company, startup, or product before an interview.  
> Provide a company name, plus an optional public website or GitHub repository, and the agent returns a structured scouting brief for smarter preparation.

---

## ✨ Overview

This project is intentionally **small, focused, and readable**.

It is designed to demonstrate:

- **ConnectOnion** as the agent runtime
- **plain Python functions** as tools
- **OpenAI API** as the model layer
- a practical **interview-prep workflow**
- a path toward **remote-callable agent hosting**

Rather than trying to be a full research platform, this repo shows a clean and minimal example of an agent that does one thing well.

---

## 🚀 What it does

The agent takes:

- a **company name** *(required)*
- a **website URL** *(optional)*
- a **GitHub repository URL** *(optional)*

It then produces a scouting brief with these seven sections:

| Section | Description |
|---|---|
| **1. One-line summary** | A concise description of the company in one sentence |
| **2. What the company/product does** | A practical explanation of the core product, platform, or business |
| **3. Product philosophy / worldview** | A short interpretation of how the company seems to think |
| **4. Key differentiators** | Meaningful differences versus generic alternatives |
| **5. Risks / open questions** | Unknowns, tradeoffs, or concerns worth watching |
| **6. Interview talking points** | Useful points to raise in a founder or team conversation |
| **7. Three smart questions to ask the founder** | Questions that show preparation and product judgment |

---

## 🧩 Why this project uses ConnectOnion

This repo demonstrates ConnectOnion in a direct and recognizable way:

- `Agent(...)` is used as the core runtime
- plain Python functions are attached as **tools**
- `agent.input(...)` is used for the main task flow
- `agent.auto_debug()` is available for debugging
- `host(agent)` is available for remote-callable mode when supported

> [!TIP]
> This is **not** a hand-rolled custom loop pretending to be an agent.  
> It uses the framework in the way the framework is intended to be used.

---

## 📦 Current scope

> [!IMPORTANT]
> This is a **demo agent**, not a full production research system.

### Supported right now

- extracting visible text from a public webpage
- fetching a public GitHub README from common default locations
- producing a concise interview-prep brief from available public materials

### Not supported yet

- authenticated websites
- private GitHub repositories
- JavaScript-heavy dynamic scraping
- multi-page crawling
- persistence or databases
- a web frontend

---

## 🗂 Project structure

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

## ✅ Requirements

Before running the project, make sure you have:

* **Python 3.11+**
* an **OpenAI API key**
* an internet connection for:

  * fetching public website / GitHub content
  * sending model requests

---

## ⚙️ Setup

### 1. Clone the repository

**GitHub:**
`https://github.com/BraxSim/Scout-Agent`

### 2. Create a virtual environment

Use your preferred Python virtual environment workflow.

### 3. Install dependencies

Install all packages from `requirements.txt`.

### 4. Create your environment file

Copy `.env.example` to `.env`, then replace the placeholder value with your real OpenAI API key.

Your `.env` file should contain:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

---

## ▶️ Running the agent

### Normal mode

Run the main script normally.

You will be prompted for:

* company name
* website URL *(optional)*
* GitHub repository URL *(optional)*

The agent will gather available public materials and return the seven-part scouting brief.

### Debug mode

Run the project with:

```bash
python main.py --debug
```

This enables the ConnectOnion debugging flow so you can inspect how the agent behaves.

### Serve mode

Run the project with:

```bash
python main.py --serve
```

This attempts to expose the agent through ConnectOnion hosting.

> [!WARNING]
> Serve mode depends on the installed ConnectOnion version supporting `host`.
> If `host` is unavailable, the script should report that cleanly instead of crashing.

---

## 🧪 Example usage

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

## 🛠 Tools

### `fetch_website_text(url)`

Fetches visible text from a public webpage.

### `fetch_github_readme(repo_url)`

Fetches README content from a public GitHub repository.

### `normalize_inputs(...)`

Turns raw user input into a compact, clean context block.

### `build_source_bundle(...)`

Combines user input, website text, and GitHub README text into one structured source bundle for the agent.

---

## 📝 Notes

* If `OPENAI_API_KEY` is missing, the script exits early with an error message.
* Website extraction is **best-effort** and may be weak on JavaScript-heavy websites.
* GitHub README fetching currently works only for **public repositories** and **common README file names**.
* Very long source texts are trimmed before being passed onward.
* This project is meant to show:

  * a clean ConnectOnion demo
  * a practical startup interview workflow
  * not exhaustive web crawling or enterprise-grade research coverage

---

## 🧠 Design philosophy

> **Do one thing clearly, and make the framework usage obvious.**

This project favors:

* small scope
* readable code
* minimal abstraction
* practical output
* easy local demo
* clear ConnectOnion usage

---

## 🔮 Suggested next improvements

* improve GitHub README branch and file detection
* add optional company homepage auto-discovery
* support basic markdown cleanup for README content
* add structured JSON output mode
* add tests for tool functions
* pin and document a known-good ConnectOnion version
* upgrade and document the OpenAI SDK path if moving to a newer client version

---

## 🙌 Credits

Built as a minimal **ConnectOnion + OpenAI** demo for startup scouting and interview preparation.

```

