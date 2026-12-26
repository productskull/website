# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright==1.66.1"]
# ///
"""Takes the pictures of Bregma for the site, from an invented workspace that is made anew each time.

    uv run tools/pictures.py                     all pictures of Bregma, light and dark
    uv run tools/pictures.py --only shot-tasks   one of them
    uv run tools/pictures.py --share             the two share pictures instead

It writes into content/bregma/ and static/img/. `git diff` shows what changed, `git restore` takes it back.
Needs Google Chrome, uv, and a released Bregma in --app. No real workspace is ever opened.
"""

import argparse
import datetime as dt
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from playwright.sync_api import Page, sync_playwright

SITE = Path(__file__).resolve().parents[1]
DEMO = SITE / "tools/demo"
APP = SITE.parent / "bregma-app-live"

# name: address, width and height of the window, what part of it (x, y, width; None is all of it)
SHOTS = {
    "shot-home": ("/", 1440, 510, None),
    "shot-tasks": ("/tasks", 1200, 540, None),
    "shot-wiki": ("/wiki/pages/projects/team-pilot.md", 1200, 640, (217, 4, 983)),
    "shot-feed": ("/wiki", 1200, 640, (217, 4, 800)),
}


def prepare(name: str, page: Page) -> None:
    """What has to be clicked before a picture. It fails loudly when the app looks different by now."""
    if name == "shot-tasks":
        page.get_by_text("This week").first.click()
        page.get_by_text("In progress").first.wait_for()
    if name == "shot-wiki":
        page.locator("button.source-number").nth(4).click()
        page.get_by_role("button", name="Close").wait_for()
    if name == "shot-feed":
        entry = page.locator("h2, h3").filter(has_text="Pilot check, week 3").first
        entry.evaluate("e => window.scrollTo({top: e.getBoundingClientRect().top + scrollY - 40, behavior: 'instant'})")


class Demo:
    """The invented workspace, with its own place for sign-ins, so nothing of the person's is touched."""

    def __init__(self, app: Path, home: Path):
        self.app, self.folder = app, home / "meeting-check"
        self.env = {**os.environ, "BREGMA_STATE_DIR": str(home / "state")}
        self.env.pop("VIRTUAL_ENV", None)

    def words(self, *args: str) -> list[str]:
        return ["uv", "run", "--quiet", "--project", str(self.app), "bregma", *args]

    def run(self, *args: str, text: str | None = None) -> str:
        done = subprocess.run(self.words(*args), env=self.env, input=text, capture_output=True, text=True, timeout=120)
        if done.returncode:
            sys.exit(f"bregma {' '.join(args[:3])} failed:\n{done.stderr or done.stdout}")
        return done.stdout

    def make(self) -> None:
        self.run("setup", str(self.folder), "--name", "Meeting check", "--person", "Robin Ellis",
                 "--language", "en", "--theme", "skull-green", "--yes")
        shutil.copytree(DEMO, self.folder, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("tasks.json", "week.md", "bregma-settings"))
        shutil.copytree(DEMO / "bregma-settings", self.folder / ".bregma", dirs_exist_ok=True)
        today = dt.date.today()
        sunday = today + dt.timedelta(days=6 - today.weekday())
        for task in json.loads((DEMO / "tasks.json").read_text()):
            when, options = task.get("in"), []
            if when is not None:
                due = min(today + dt.timedelta(days=1), sunday) if when == "this week" else today + dt.timedelta(days=when)
                options += ["--due", due.isoformat()]
            for key in ("priority", "status", "project", "waiting-on", "note"):
                if key in task:
                    options += [f"--{key}", "-" if key == "note" else task[key]]
            made = json.loads(self.run("task", "add", task["title"], "--folder", str(self.folder), "--json",
                                       *options, text=task.get("note")))
            if task.get("done"):
                self.run("task", "done", find_name(made), "--folder", str(self.folder))
        year, week, _ = today.isocalendar()
        outcomes = (DEMO / "week.md").read_text()
        (self.folder / f"notes/{year}-W{week:02}-week.md").write_text(outcomes)

        self.settle()

    def settle(self) -> None:
        """The last run of the wiki and the tool were this morning, whenever the pictures are taken."""
        now = dt.datetime.now().astimezone()
        at = min(now, now.replace(hour=8, minute=5, second=0, microsecond=0)).isoformat(timespec="seconds")
        for state in (Path(self.env["BREGMA_STATE_DIR"])).glob("*/"):
            (state / "wiki-run.json").write_text(json.dumps({"problem": None, "running": None, "last": at}))
        card = self.folder / ".bregma/tool-waiting-longest.json"
        card.write_text(json.dumps(json.loads(card.read_text()) | {"at": at}))

    def link(self, port: int) -> str:
        said = self.run("serve", str(self.folder), "--port", str(port))
        return re.search(r"http\S+/login\S+", said).group(0)


def find_name(answer: object) -> str:
    found = re.search(r'"name": ?"([^"]+\.md)"', json.dumps(answer))
    return found.group(1) if found else sys.exit("`bregma task add --json` answers in another form by now")


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def take(link: str, port: int, mode: str, names: list[str]) -> None:
    with sync_playwright() as play:
        browser = play.chromium.launch(channel="chrome")
        page = browser.new_context(device_scale_factor=2, color_scheme=mode).new_page()
        page.set_default_timeout(10_000)
        page.goto(link)
        for name in names:
            address, width, height, part = SHOTS[name]
            page.set_viewport_size({"width": width, "height": height})
            page.goto(f"http://127.0.0.1:{port}{address}")
            page.wait_for_load_state("networkidle")
            prepare(name, page)
            page.mouse.move(width - 1, 1)
            page.wait_for_timeout(400)
            clip = {"clip": {"x": part[0], "y": part[1], "width": part[2], "height": height - part[1]}} if part else {}
            page.screenshot(path=SITE / f"content/bregma/{name}-{mode}.png", **clip)
        browser.close()


def bregma_pictures(app: Path, names: list[str]) -> None:
    version = subprocess.run(["git", "describe", "--tags", "--exact-match"], cwd=app, capture_output=True, text=True)
    if version.returncode:
        sys.exit(f"{app} is not at a release. Pictures are only taken from a released version.")
    with tempfile.TemporaryDirectory() as home:
        demo, port = Demo(app, Path(home)), free_port()
        demo.make()
        server = subprocess.Popen(demo.words("serve", str(demo.folder), "--port", str(port)), env=demo.env,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)
        try:
            for line in server.stdout:
                if "/login" in line:
                    break
            else:
                sys.exit("Bregma did not start")
            links = {mode: demo.link(port) for mode in ("light", "dark")}
            with ThreadPoolExecutor(2) as pool:
                list(pool.map(lambda mode: take(links[mode], port, mode, names), links))
        finally:
            os.killpg(server.pid, signal.SIGINT)
            server.wait(15)
    print(f"{len(names) * 2} pictures of {version.stdout.strip()} in content/bregma/. Look at each of them.")


def share_pictures() -> None:
    texts = json.loads((SITE / "tools/share.json").read_text())
    with sync_playwright() as play:
        page = play.chromium.launch(channel="chrome").new_page(viewport={"width": 1200, "height": 630})
        for name, text in texts.items():
            page.goto((SITE / "tools/share.html").as_uri())
            page.evaluate("""t => {
                document.getElementById('name').textContent = t.name;
                document.getElementById('title').innerHTML = t.title;
                document.getElementById('line').textContent = t.line;
            }""", text)
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(200)
            page.screenshot(path=SITE / f"static/img/{name}.png")
    print(f"{len(texts)} share pictures in static/img/. Look at each of them.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--app", type=Path, default=APP, help=f"checkout of a released Bregma; default {APP.name} beside this repo")
    parser.add_argument("--only", choices=SHOTS, action="append")
    parser.add_argument("--share", action="store_true")
    args = parser.parse_args()
    share_pictures() if args.share else bregma_pictures(args.app.resolve(), args.only or list(SHOTS))


if __name__ == "__main__":
    main()
