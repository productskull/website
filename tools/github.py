# /// script
# requires-python = ">=3.12"
# ///
"""Checks what GitHub and PyPI say about Bregma, beside what the site says.

    uv run tools/github.py                         what is public now
    uv run tools/github.py --draft ../bregma-app   the README of a checkout, before it is released

PyPI keeps the README of each release for good. So the README has to be right before a release, the rest after it.
Exit code 0 when nothing is wrong. It only reads. What the texts mean, a person or an agent has to read.
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/productskull"
API = "https://api.github.com"
# How many people use it and how proven it is stays open. The rest is as on the site
WORDS = r"(?i:used by one person|only one who uses|not (?:yet )?proven|not public yet)|ProductSkull|—"


def ask(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "site-check"})
    with urllib.request.urlopen(request, timeout=20) as answer:
        return answer.read()


def answers(url: str) -> str:
    try:
        ask(url)
    except urllib.error.HTTPError as error:
        # Some sites turn away programs. That says nothing about the link
        return "" if error.code in (403, 429, 999) else f"{url} answers {error.code}"
    except OSError as error:
        return f"{url} does not answer: {error}"
    return ""


def links(text: str) -> list[str]:
    return re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:href|src)="([^"]+)"', text)


def check_text(name: str, text: str) -> list[str]:
    wrong = [f"{name} says {found!r}" for found in sorted(set(re.findall(WORDS, text)))]
    found = sorted({link.split("#")[0] for link in links(text) if not link.startswith(("#", "mailto:"))})
    wrong += [f"{name} has a link that does not work on PyPI: {link}" for link in found if not link.startswith("https://")]
    with ThreadPoolExecutor(8) as pool:
        wrong += [f"{name}: {bad}" for bad in pool.map(answers, [x for x in found if x.startswith("https://")]) if bad]
    return wrong


def check_commands(readme: str) -> list[str]:
    page = (SITE / "content/bregma/index.md").read_text()
    commands = re.findall(r"^((?:uv|bregma) .+)$", page, re.M)
    if not commands:
        return ["the Bregma page shows no commands any more. Repair tools/github.py"]
    return [f"the site says `{command}`, the README does not" for command in commands if command not in readme.splitlines()]


def public() -> tuple[list[str], list[str]]:
    readme, front = (ask(f"{RAW}/{path}").decode() for path in ("bregma/main/README.md", ".github/main/profile/README.md"))
    repo, org, release = (json.loads(ask(f"{API}/{path}")) for path in
                          ("repos/productskull/bregma", "orgs/productskull", "repos/productskull/bregma/releases/latest"))
    package = json.loads(ask("https://pypi.org/pypi/bregma/json"))["info"]
    site = json.loads((SITE / "data/bregma.json").read_text())["version"]
    wrong = check_text("README", readme) + check_text("front page", front) + check_commands(readme)
    for name, version in (("GitHub", release["tag_name"].removeprefix("v")), ("PyPI", package["version"])):
        if version != site:
            wrong.append(f"{name} has {version}, the site was checked against {site}")
    for name, text in (("description of the repo", repo["description"]), ("line of the organisation", org["description"])):
        if not text:
            wrong.append(f"the {name} is empty")
        wrong += [f"the {name} says {found!r}" for found in re.findall(WORDS, text or "")]
    notes = [f"repo: {repo['description']} ({repo['homepage']})", f"organisation: {org['description']} ({org['blog']})",
             f"PyPI: {package['summary']}"]
    if package["description"].strip() != readme.strip():
        notes.append("PyPI shows an older README. It changes with the next release")
    return wrong, notes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--draft", type=Path, metavar="CHECKOUT", help="check README.md in this checkout of Bregma instead")
    args = parser.parse_args()
    if args.draft:
        readme = (args.draft / "README.md").read_text()
        wrong, notes = check_text("README", readme) + check_commands(readme), []
    else:
        wrong, notes = public()
    for line in wrong:
        print(f"  wrong: {line}")
    if not wrong:
        print("  nothing wrong")
    for line in notes:
        print(f"  read: {line}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
