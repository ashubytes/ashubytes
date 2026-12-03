"""Refresh the recent-projects section using the GitHub public repositories API."""
import json
import os
import re
import textwrap
import urllib.request
from pathlib import Path

USER = os.environ.get("GH_USER", "ashubytes")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- recent_projects starts -->", "<!-- recent_projects ends -->"

def fetch_repos():
    url = f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=50&type=owner"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def build_lines(repos):
    lines = []
    for repo in repos:
        if repo.get("fork") or repo.get("private") or repo.get("archived") or repo["name"].lower() == USER.lower():
            continue
        description = " ".join((repo.get("description") or "").split())
        if len(description) < 12:
            continue
        description = textwrap.shorten(description, 80, placeholder="…")
        lines.append(f"- [{repo['name']}]({repo['html_url']}) — {description}")
        if len(lines) == 5:
            break
    return lines or ["_Your recent public projects will appear here automatically._"]

def main():
    text = README.read_text(encoding="utf-8")
    block = "\n".join(build_lines(fetch_repos()))
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    updated = pattern.sub(lambda _: f"{START}\n\n{block}\n\n{END}", text)
    if updated != text:
        README.write_text(updated, encoding="utf-8")
        print("README updated")
    else:
        print("No change")

if __name__ == "__main__":
    main()
