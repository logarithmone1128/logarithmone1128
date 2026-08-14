#!/usr/bin/env python3
"""Refresh contribution states and render the profile README table."""

from __future__ import annotations

import json
import os
import pathlib
import urllib.request


ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "evidence" / "contributions.json"
README_PATH = ROOT / "README.md"
START = "<!-- contributions:start -->"
END = "<!-- contributions:end -->"

STATE_LABELS = {
    "under_review": "Under review",
    "merged": "Merged",
    "closed": "Closed",
}


def fetch_pull_request(owner: str, repo: str, number: int) -> dict:
    request = urllib.request.Request(
        f"https://api.github.com/repos/{owner}/{repo}/pulls/{number}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "logarithmone1128-profile",
        },
    )
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def normalized_state(pull_request: dict) -> str:
    if pull_request.get("merged_at"):
        return "merged"
    if pull_request.get("state") == "open":
        return "under_review"
    return "closed"


def evidence_links(item: dict) -> str:
    base = f"https://github.com/{item['owner']}/{item['repo']}"
    links = []
    if issue_number := item.get("issue_number"):
        links.append(f"[Issue #{issue_number}]({base}/issues/{issue_number})")
    links.append(f"[PR #{item['number']}]({base}/pull/{item['number']})")
    links.append(item["verification"])
    return " · ".join(links)


def render_table(items: list[dict]) -> str:
    rows = [
        "| Project | Change | Evidence | State |",
        "| --- | --- | --- | --- |",
    ]
    for item in items:
        repo_url = f"https://github.com/{item['owner']}/{item['repo']}"
        project = f"[`{item['owner']}/{item['repo']}`]({repo_url})"
        label = STATE_LABELS[item["state"]]
        rows.append(
            f"| {project} | {item['change']} | {evidence_links(item)} | **{label}** |"
        )
    return "\n".join(rows)


def replace_section(readme: str, rendered: str) -> str:
    before, remainder = readme.split(START, 1)
    _, after = remainder.split(END, 1)
    return f"{before}{START}\n{rendered}\n{END}{after}"


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    for item in data["items"]:
        pull_request = fetch_pull_request(
            item["owner"], item["repo"], item["number"]
        )
        item["state"] = normalized_state(pull_request)

    DATA_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    readme = README_PATH.read_text(encoding="utf-8")
    README_PATH.write_text(
        replace_section(readme, render_table(data["items"])), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
