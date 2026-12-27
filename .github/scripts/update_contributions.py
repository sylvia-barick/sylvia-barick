"""Add new public PRs and issues (in other people's repos) to README.md.

Only adds rows that are missing. Existing rows are never changed, so their
wording can be edited by hand. To keep something out, add its URL to SKIP.
"""
import json
import re
import subprocess
from pathlib import Path

USER = "sylvia-barick"
SINCE = "2026-11-01"  # older pull requests are left out on purpose
SKIP = set()
README = Path("README.md")


def search(kind):
    query = f"author:{USER} is:{kind} is:public -user:{USER} created:>={SINCE}"
    out = subprocess.run(
        ["gh", "api", "-X", "GET", "search/issues", "-f", f"q={query}",
         "-f", "per_page=100", "-f", "sort=created", "-f", "order=asc",
         "--paginate", "--jq", ".items[] | {title, number, html_url}"],
        check=True, capture_output=True, text=True).stdout
    return [json.loads(line) for line in out.splitlines() if line]


def clean(title):
    title = re.sub(r"^\s*\[[^\]]*\]\s*:?\s*", "", title)             # [Bug]:
    title = re.sub(r"^(\w+(\([^)]*\))?!?|bug report):\s+", "", title, flags=re.I)  # fix(x):
    title = re.sub(r"\s*\(#\d+\)\s*$", "", title)                    # (#123)
    title = " ".join(title.replace("`", "").split())
    title = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    title = re.sub(r"([\\|\[\]*_])", r"\\\1", title)
    return title[:1].upper() + title[1:]


def project_name(readme, repo):
    """Reuse the name already written for this repo, else the repo's own name."""
    row = re.search(rf"^\| (\*\*.+?) \|.*github\.com/{re.escape(repo)}/", readme, re.M)
    return row.group(1) if row else f"**{repo.split('/')[1]}**"


def add_rows(readme, kind, marker, badge):
    end = f"<!-- {marker}:end -->"
    if readme.count(end) != 1:
        raise SystemExit(f"README.md must contain {end} exactly once")
    for item in search(kind):
        url, number = item["html_url"], item["number"]
        if url in SKIP or f"({url})" in readme:
            continue
        repo = "/".join(url.split("/")[3:5])
        status = f"https://img.shields.io/github/{badge}/detail/state/{repo}/{number}?label="
        row = (f"| {project_name(readme, repo)} | {clean(item['title'])} "
               f"| [#{number}]({url}) | ![Status]({status}) |\n")
        # The marker sits after a blank line, so the row goes before that line.
        readme = readme.replace("\n" + end, row + "\n" + end)
        print("added", url)
    return readme


text = README.read_text(encoding="utf-8")
new = add_rows(text, "pr", "pull-requests", "pulls")
new = add_rows(new, "issue", "bug-reports", "issues")
if new != text:
    README.write_text(new, encoding="utf-8")
else:
    print("nothing new")
