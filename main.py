#!/usr/bin/env python3
"""
Startup Scout Agent - CLI-first tool for interview prep using ConnectOnion framework and OpenAI API.

This demonstrates proper ConnectOnion usage:
- Agent as core runtime with tools
- Plain Python functions as tools
- OpenAI API integration via model parameter
- Debug mode with agent.auto_debug()
- Serve mode with host(agent)
"""

import os
import sys
import argparse
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ConnectOnion imports - framework for agent runtime
from connectonion import Agent

try:
    from connectonion import host
except ImportError:
    host = None

# Our custom tools
from tools import fetch_website_text, fetch_github_readme, normalize_inputs, build_source_bundle

# System prompt
from prompts import SCOUT_SYSTEM_PROMPT


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="Startup Scout Agent for interview preparation")
    parser.add_argument("--debug", action="store_true", help="Run agent in debug mode")
    parser.add_argument("--serve", action="store_true", help="Run agent in serve mode")

    args = parser.parse_args()

    # Ensure OPENAI_API_KEY is set before initializing agent
    if not os.getenv("OPENAI_API_KEY"):
        print("ERROR: OPENAI_API_KEY is not set. Please add it to .env or environment variables and rerun.")
        print("Copy .env.example to .env and set OPENAI_API_KEY=your_key")
        sys.exit(1)

    # Create ConnectOnion agent - core framework usage
    # Agent orchestrates LLM calls and tool usage
    agent = Agent(
        name="startup_scout",
        tools=[fetch_website_text, fetch_github_readme, normalize_inputs, build_source_bundle],  # functions = tools
        system_prompt=SCOUT_SYSTEM_PROMPT,
        model="gpt-4o-mini"  # OpenAI API integration - simplest correct way
    )

    if args.debug:
        # ConnectOnion debug mode - interactive debugging
        print("Starting ConnectOnion debug mode...")
        agent.auto_debug()

    elif args.serve:
        # ConnectOnion serve mode - HTTP server + P2P relay
        if host is None:
            print("Serve mode not available in this ConnectOnion version.")
        else:
            print("Starting ConnectOnion serve mode...")
            host(agent)

    else:
        # Normal CLI flow
        print("🚀 Startup Scout Agent")
        print("Enter details for analysis:")

        company_name = input("Company name: ").strip()
        if not company_name:
            print("Company name is required.")
            return

        website_url = input("Website URL (optional): ").strip()
        github_url = input("GitHub repo URL (optional): ").strip()

        # Build task prompt for agent
        task_prompt = f"""
Analyze the following startup or company for interview preparation.

Company name: {company_name}
Website URL: {website_url or "Not provided"}
GitHub URL: {github_url or "Not provided"}

Please gather and use the available public materials through the provided tools.
Return the final answer in the required seven-section format.
"""

        print("\n🔍 Analyzing... (this may take a moment)")

        # Call agent.input() - ConnectOnion core method for agent interaction
        result = agent.input(task_prompt)

        print("\n" + "="*60)
        print("STARTUP SCOUT REPORT")
        print("="*60)
        print(result)
        print("="*60)


if __name__ == "__main__":
    main()