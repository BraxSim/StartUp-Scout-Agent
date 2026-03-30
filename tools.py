from __future__ import annotations

import re
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup


def fetch_website_text(url: str) -> str:
    """Fetch visible text content from a public website."""
    try:
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"}:
            return f"Website fetch failed: invalid URL scheme for {url}"

        response = requests.get(
            url,
            timeout=12,
            headers={"User-Agent": "StartupScoutAgent/1.0"}
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator="\n")
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = re.sub(r"[ \t]+", " ", text).strip()

        if not text:
            return "Website fetch succeeded but no visible text was extracted."

        return text[:12000]
    except Exception as e:
        return f"Website fetch failed: {e}"


def fetch_github_readme(repo_url: str) -> str:
    """Fetch README content from a public GitHub repository."""
    try:
        parsed = urlparse(repo_url)
        if "github.com" not in parsed.netloc:
            return f"GitHub README fetch failed: not a GitHub URL: {repo_url}"

        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) < 2:
            return f"GitHub README fetch failed: could not parse owner/repo from {repo_url}"

        owner, repo = parts[0], parts[1]

        candidates = [
            f"https://raw.githubusercontent.com/{owner}/{repo}/main/README.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/master/README.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/main/README.rst",
            f"https://raw.githubusercontent.com/{owner}/{repo}/master/README.rst",
            f"https://raw.githubusercontent.com/{owner}/{repo}/main/README.txt",
            f"https://raw.githubusercontent.com/{owner}/{repo}/master/README.txt",
        ]

        for raw_url in candidates:
            response = requests.get(
                raw_url,
                timeout=12,
                headers={"User-Agent": "StartupScoutAgent/1.0"}
            )
            if response.status_code == 200 and response.text.strip():
                return response.text[:12000]

        return f"GitHub README fetch failed: no public README found for {owner}/{repo}"
    except Exception as e:
        return f"GitHub README fetch failed: {e}"


def normalize_inputs(company_name: str, website_url: str = "", github_url: str = "") -> str:
    """Normalize raw user inputs into a clean context block."""
    return (
        f"Company name: {company_name or 'Not provided'}\n"
        f"Website URL: {website_url or 'Not provided'}\n"
        f"GitHub URL: {github_url or 'Not provided'}\n"
    )


def build_source_bundle(company_name: str, website_url: str = "", github_url: str = "") -> str:
    """Build a single structured source bundle from public inputs."""
    parts = [
        "=== USER INPUTS ===",
        normalize_inputs(company_name, website_url, github_url),
    ]

    if website_url:
        parts.extend([
            "\n=== WEBSITE TEXT ===",
            fetch_website_text(website_url),
        ])
    else:
        parts.extend([
            "\n=== WEBSITE TEXT ===",
            "No website URL provided.",
        ])

    if github_url:
        parts.extend([
            "\n=== GITHUB README ===",
            fetch_github_readme(github_url),
        ])
    else:
        parts.extend([
            "\n=== GITHUB README ===",
            "No GitHub URL provided.",
        ])

    return "\n".join(parts)