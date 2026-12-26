# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright==1.66.1", "pillow==12.0.0"]
# ///
"""Builds the site and looks at every page: phone and computer, light and dark. Shows old beside new.

    uv run tools/check.py              the files here, compared with what is on main
    uv run tools/check.py --old v1     compared with another commit
    uv run tools/check.py --live       the real https://productskull.com, nothing compared

Exit code 0 when nothing is wrong. The pictures are in .check/ (not in git): old on the left, new on the right,
only the parts that differ. Needs Hugo and Google Chrome.
"""

import argparse
import functools
import http.server
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[1]
OUT = SITE / ".check"
LIVE = "https://productskull.com"
LOOKS = [(w, name, mode) for w, name in ((390, "phone"), (1280, "wide")) for mode in ("light", "dark")]
# Not on the site: the old spelling, em-dashes, words of the first version, things that are not offered
WORDS = r"ProductSkull|—|pterion|kill switch|coaching|advising|picture follows|[Nn]ot public yet"
PART = 2000  # pixels in height of one picture for comparing


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_: object) -> None:
        pass


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128  # eight browsers ask at once; the default of 5 turns some away


def build(source: Path, target: Path) -> str:
    """Builds the site for a local address and serves it. Any warning of Hugo stops here."""
    server = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=str(target)))
    base = f"http://127.0.0.1:{server.server_port}"
    done = subprocess.run(["hugo", "--panicOnWarning", "-s", str(source), "-d", str(target), "-b", base + "/"],
                          capture_output=True, text=True)
    if done.returncode:
        sys.exit(f"Hugo does not build it:\n{done.stdout}{done.stderr}")
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return base


def old_source(ref: str, folder: Path) -> Path:
    packed = subprocess.run(["git", "archive", ref], cwd=SITE, capture_output=True, check=True).stdout
    subprocess.run(["tar", "-x", "-C", str(folder)], input=packed, check=True)
    return folder


def look(base: str, pages: list[str], folder: Path, look_at: tuple[int, str, str]) -> tuple[list[str], dict]:
    """One width and mode over all pages: a picture of each, and what is wrong."""
    width, name, mode = look_at
    wrong, seen = [], {}
    with sync_playwright() as play:
        browser = play.chromium.launch(channel="chrome")
        page = browser.new_context(viewport={"width": width, "height": 800}, color_scheme=mode).new_page()
        page.on("request", lambda r: r.url.startswith((base, "data:")) or wrong.append(f"loads from outside: {r.url}"))
        page.on("response", lambda r: r.status >= 400 and wrong.append(f"{r.status} for {r.url}"))
        page.on("console", lambda m: m.type == "error" and wrong.append(f"error in the browser: {m.text}"))
        for path in pages:
            page.goto(base + path)
            page.evaluate("() => document.querySelectorAll('img').forEach(i => i.loading = 'eager')")
            page.wait_for_load_state("networkidle")
            page.evaluate("() => Promise.all([...document.images].filter(i => i.offsetParent).map(i => i.decode().catch(() => 0)))")
            seen[path] = page.evaluate("""() => ({
                text: document.body.innerText + document.title + [...document.querySelectorAll('meta[content]')].map(m => m.content).join(' '),
                links: [...document.querySelectorAll('a[href]')].map(a => a.href),
                ids: [...document.querySelectorAll('[id]')].map(e => e.id),
                empty: [...document.images].filter(i => i.offsetParent && !i.naturalWidth).map(i => i.src),
                nameless: [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.src),
                share: document.querySelector('meta[property="og:image"]')?.content || '',
                wide: document.documentElement.scrollWidth > innerWidth})""")
            now = seen[path]
            wrong += [f"{path} picture is empty: {i}" for i in now["empty"]]
            wrong += [f"{path} picture has no alt text: {i}" for i in now["nameless"]]
            if now["wide"]:
                wrong.append(f"{path} is wider than the screen ({name})")
            page.screenshot(path=folder / f"{path.strip('/') or 'home'}-{name}-{mode}.png", full_page=True)
        browser.close()
    return wrong, seen


def words_and_links(base: str, pages: list[str], seen: dict) -> list[str]:
    wrong = []
    for path, now in seen.items():
        wrong += [f"{path} says {found!r}" for found in sorted(set(re.findall(WORDS, now["text"])))]
        for link in now["links"]:
            if link.startswith(base):
                to, _, part = link.removeprefix(base).partition("#")
                if to not in pages:
                    wrong.append(f"{path} links to {to}, which is not there")
                elif part and part not in seen[to]["ids"]:
                    wrong.append(f"{path} links to {to}#{part}, which is not there")
        if not now["share"].startswith((base, LIVE)):
            wrong.append(f"{path} has no share picture")
    version = json.loads((SITE / "data/bregma.json").read_text())["version"]
    if version not in seen["/bregma/"]["text"]:
        wrong.append(f"/bregma/ does not name version {version} from data/bregma.json")
    return wrong


def compare(old: Path, new: Path) -> list[str]:
    """Old and new side by side, cut into parts, without those that are the same."""
    made = []
    for path in sorted(new.glob("*.png")):
        right = Image.open(path).convert("RGB")
        left = Image.open(old / path.name).convert("RGB") if (old / path.name).exists() else Image.new("RGB", (right.width, 1))
        for number, top in enumerate(range(0, max(left.height, right.height), PART), 1):
            a, b = (Image.new("RGB", (right.width, PART), "#888") for _ in "ab")
            a.paste(left.crop((0, top, left.width, min(top + PART, left.height))) if top < left.height else a)
            b.paste(right.crop((0, top, right.width, min(top + PART, right.height))) if top < right.height else b)
            # The edges of letters differ a little from run to run. That is no difference.
            if ImageChops.difference(a, b).convert("L").point(lambda v: 255 * (v > 40)).getbbox():
                both = Image.new("RGB", (right.width * 2 + 20, PART), "#c00")
                both.paste(a, (0, 0))
                both.paste(b, (right.width + 20, 0))
                both.save(OUT / f"{path.stem}-{number}.png")
                made.append(f"{path.stem}-{number}.png")
    return made


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--old", default="main", help="commit to compare with; default main")
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp)
        for name in ("old", "new", "old-src", "old-pictures", "new-pictures"):
            (home / name).mkdir()
        base = LIVE if args.live else build(SITE, home / "new")
        pages = ["/" + "/".join(p.parent.relative_to(SITE / "content").parts) + "/" if p.name == "index.md" else f"/{p.stem}/"
                 for p in sorted((SITE / "content").rglob("*.md")) if p.name != "_index.md"] + ["/"]
        jobs = [(base, pages, home / "new-pictures", w) for w in LOOKS]
        if not args.live:
            before = old_source(args.old, home / "old-src")
            old_pages = [p for p in pages if p == "/" or any((before / "content" / (p.strip("/") + end)).exists() for end in (".md", "/index.md"))]
            jobs += [(build(before, home / "old"), old_pages, home / "old-pictures", w) for w in LOOKS[:1]]
            old_base = jobs[-1][0]
            jobs += [(old_base, old_pages, home / "old-pictures", w) for w in LOOKS[1:]]
        with ThreadPoolExecutor(4) as pool:
            results = list(pool.map(lambda job: look(*job), jobs))[:len(LOOKS)]
        wrong = [w for found, _ in results for w in found] + words_and_links(base, pages, results[0][1])
        made = [] if args.live else compare(home / "old-pictures", home / "new-pictures")
        if args.live:
            for picture in (home / "new-pictures").iterdir():
                shutil.copy(picture, OUT)
    print(f"{len(pages)} pages, {len(LOOKS)} looks each, {base}")
    for line in dict.fromkeys(wrong):
        print(f"  wrong: {line}")
    if not wrong:
        print("  nothing wrong")
    if not args.live:
        print(f"  different from {args.old}: {', '.join(made) or 'nothing'}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
