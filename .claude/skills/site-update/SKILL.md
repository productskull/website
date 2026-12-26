---
name: site-update
description: Keep what the public reads about Bregma right. Before a release, its README. After it, productskull.com and the texts on GitHub. Use it in every release, and for "update the site", "update the README", "is the site up to date", "new screenshots for the site".
---

# Site update

Two moments in every release. Most releases change little or nothing. Nothing goes public without the owner's yes.

| When | What | Steps |
|---|---|---|
| **Before the release** | The README of Bregma. PyPI keeps the one of each release for good, so afterwards it is too late | 0 |
| **After the release** | The site, and the texts on GitHub that are not in Bregma's repository | 1 to 7 |

## 0. Before the release: the README

In Bregma's repository, on the branch or `main` that will be released, and by its rules (`AGENTS.md`, `CONTRIBUTING.md`):

1. Read `CHANGELOG.md`, the part under `## Unreleased`, then the whole `README.md`. Does a sentence become wrong? Is a way out for data missing in its table? Did a command, a requirement or a limit change?
2. A new feature gets a place only if a stranger needs it to understand Bregma or to start. The rest is in the changelog.
3. Look at `docs/home.png`, the picture in the README. If Home looks different now, it needs a new one, from invented data.
4. The state stays as on the site: early, without saying how many use it or how proven it is.
5. `uv run tools/github.py --draft ../bregma-app` here has to say "nothing wrong".
6. Show the owner the old and the new words. The change is committed before the release, so that the package has it.

If the release is out already: put the README right on `main` there after the owner's yes. PyPI follows with the next release; that alone is no reason for one.

## 1. What changed

- `data/bregma.json` names the version the site was last checked against. The newest release is the newest tag in Bregma's repository, and the release copy (`../bregma-app-live`) has to be at it. If not, stop and say so.
- Read `CHANGELOG.md` there from the one to the other, then `git diff OLD NEW -- README.md docs bregma/setup/templates/en`.
- Work on a branch of this repository, made from `main`.

## 2. Go through every claim

`tools/claims.md` lists what the site says and where to check it. Go through **all** lines, not only those the changelog brings to mind: a release makes old sentences wrong more often than it needs new ones. How many people use it and how well proven it is stays open on the page: it is not brought up, and nothing is claimed about it, unless the owner gives a fact.

## 3. Decide

Say one of these, with one reason:

| Answer | When |
|---|---|
| **Version only** | A fix, or something a visitor would not miss |
| **Text** | A claim is wrong or too narrow now, something listed as missing is there, or something new answers a question a visitor has |
| **Text and pictures** | The app looks different in a place that is shown |

A new feature is no reason by itself. The page is for a product manager who has never heard of Bregma and gives it one minute. When something comes in, look for what can go. Nothing is announced that is not released.

## 4. Change it

1. `data/bregma.json`: version and month.
2. The text, by the owner's skill `brand-voice` if it is there, also for the README in step 0: plain words, sentences of different length, sentence case, no em-dashes, no big promises. Say what it does, and its limits in the same place.
3. Pictures: `uv run tools/pictures.py`. **Take them in any case and look at them**, so that a change of the look is not missed. If they show the same as before apart from dates, take them back with `git restore content/bregma/shot-*.png`. When the script stops, the app has changed there: look at it and repair the script.
4. The words on the share pictures are in `tools/share.json`, and `uv run tools/pictures.py --share` makes them.
5. `tools/claims.md`, for every sentence that is new, changed or gone.

Data in pictures and examples is invented (`tools/demo/`). No real workspace, person or company, and no employer as user or reason.

## 5. Check

- `uv run tools/check.py` has to say "nothing wrong". Look at the pictures it leaves in `.check/`: old on the left, new on the right.
- `uv run tools/github.py` compares GitHub and PyPI with the site, and prints the short texts. Read them: the description of the repository, the line of the organisation, and its front page (`profile/README.md` in `productskull/.github`). When the words of the site's opening change, these change with them, and so do the preview pictures of the repositories. Those can only be replaced in the browser, in the settings of each repository.

## 6. Ask

Show the owner, short enough for a phone: the answer from step 3, a table with the old and the new words, and the pictures of the parts that changed. Name each place that would change: site, repository, front page. Then ask for the yes.

## 7. After the yes

1. Commit on `main`, by file name, and push only `main`:
   ```bash
   git push https://github.com/productskull/website.git refs/heads/main:refs/heads/main
   ```
2. When the workflow is done: `uv run tools/check.py --live` and `uv run tools/github.py`.
3. Say what is live. If the answer was no, leave `data/bregma.json` on `main` as it is, so that the reminder stays.
