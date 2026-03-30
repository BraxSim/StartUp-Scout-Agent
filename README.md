# Startup Scout Agent

A CLI-first Startup Scout Agent for interview prep using ConnectOnion framework and OpenAI API.

## What it does

This agent analyzes startups/companies using public information (website, GitHub README) to produce structured interview preparation briefs with exact sections: one-line summary, what they do, philosophy, differentiators, risks, talking points, and questions for founder.

## Why it demonstrates ConnectOnion correctly

- Uses ConnectOnion's Agent as the core runtime
- Plain Python functions as tools (functions = tools)
- OpenAI API integration via model parameter
- Debug mode with agent.auto_debug()
- Serve mode with host(agent)

## Setup

1. Clone/download this project
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your OpenAI API key

## How to add API key

Set `OPENAI_API_KEY=your_actual_key` in `.env` file or environment variable.

## How to run normally

```bash
python main.py
```

Then follow prompts:
- Company name (required)
- Website URL (optional)
- GitHub repo URL (optional)

## How to run in debug mode

```bash
python main.py --debug
```

Launches interactive debugging session.

## How to run in serve mode

```bash
python main.py --serve
```

Starts HTTP server + P2P relay for remote access.

## Sample input/output walkthrough

**Input:**
```
Company name: OpenAI
Website URL: https://openai.com
GitHub repo URL: https://github.com/openai/openai-python
```

**Output:**
```
1. One-line summary
OpenAI is an AI research company developing safe and beneficial artificial general intelligence.

2. What the company/product does
OpenAI builds AI models and APIs for natural language processing, image generation, and more, with products like ChatGPT, DALL-E, and GPT series.

3. Product philosophy / worldview
OpenAI believes in advancing AI capabilities while ensuring safety, alignment with human values, and broad accessibility to prevent concentration of power.

4. Key differentiators
Focus on safety and ethics in AI development; open-source some models; strong research pedigree from founders.

5. Risks / open questions
Regulatory scrutiny on AI safety; competition from tech giants; potential misuse of powerful AI models.

6. Interview talking points
Discuss AI safety approaches; scaling challenges; open-source strategy; future AGI timeline.

7. Three smart questions to ask the founder
- How do you balance rapid AI advancement with safety concerns?
- What metrics do you use to measure AI alignment with human values?
- How does OpenAI plan to democratize access to advanced AI?
```