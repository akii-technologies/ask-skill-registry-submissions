"""Verify that each curated GitHub skill points to a readable SKILL.md."""
import json
from pathlib import Path
import re
import subprocess

index = Path(__file__).resolve().parents[1] / "registry/index.json"
failed = []
for skill in json.loads(index.read_text())["skills"]:
    match = re.fullmatch(r"https://github\.com/([\w.-]+)/([\w.-]+)/tree/([\w.-]+)/([\w./-]+)", skill["url"])
    if match:
        owner, repo, branch, path = match.groups()
        url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}/SKILL.md"
        result = subprocess.run(["curl", "--silent", "--show-error", "--fail", "--retry", "2",
                                 "--max-time", "20", "--output", "/dev/null", url])
        if result.returncode == 0:
            continue
    failed.append(skill["url"])
if failed:
    raise SystemExit("Unreachable skill sources:\n" + "\n".join(failed))
