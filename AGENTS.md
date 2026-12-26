# productskull.com: instructions for agents

A small Hugo site with its own theme. Everything in this repository is public, also old commits.

| Do | With |
|---|---|
| Before and after a release of Bregma: its README, this site, the texts on GitHub | The skill `.claude/skills/site-update/SKILL.md` |
| Look at it | `hugo server` |
| Check it, old beside new | `uv run tools/check.py` |
| Check GitHub and PyPI beside it | `uv run tools/github.py` |
| Take the pictures of Bregma | `uv run tools/pictures.py` |

1. **Every push to `main` goes live.** Only after the owner's yes. Push `main` by name, never `--all` or `--mirror`: a local branch may hold drafts.
2. **Only what is released is claimed.** `tools/claims.md` says where each statement can be checked.
3. All data in pictures and examples is invented. No employer is named as user, customer or reason.
4. Nothing is loaded from another host. No cookies, no tracking.
5. The wording follows the owner's skill `brand-voice`: concrete, joined sentences of different length, sentence case, no em-dashes. Without that skill, match the existing pages. "Product Skull" is two words, in addresses `productskull`.
