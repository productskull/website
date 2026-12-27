# What the public reads about Bregma, and where to check it

Each line is a statement on the site that a release can make wrong. The skill `site-update` goes through all of them.
Paths are in Bregma's repository. **A new statement on the site gets a line here in the same commit.**

| On the page | Says | Check in |
|---|---|---|
| Opening, Home | Runs on your own computer, seen in the browser, the agent works with the same files | `README.md`; `docs/SPEC.md` 1 |
| Opening, Home, State | Free and open source, Apache-2.0. Still early | `LICENSE`; `README.md` |
| Tasks | One small file each, list or board, filters, own order, views to change and save | `docs/TASKS.md` 2, 5 |
| Tasks | A backlog task moves up when one of its dates is within seven days. Planned and due are two dates, only due turns red | `docs/TASKS.md` 2, 3 |
| Tasks | A brief: started with a button, by Claude Code, from the note and the files it names. Clear tasks get none | `docs/BRIEFS.md` 1, 2, 4 |
| Tasks | Mail that asks for something becomes a task, if set up. Changes nothing in the mailbox. The person decides the priority | `docs/MAIL.md` 1, 3; `docs/FETCH.md` |
| Wiki | Documents, notes, transcripts. A button starts it, Claude Code writes pages about people, projects, products | `docs/WIKI.md` 1, 2, 5, 9 |
| Wiki | Every line leads to its source, one click opens it, originals stay unchanged | `docs/WIKI.md` 3, 4, 9 |
| Wiki | The feed shows each change with the words behind it. Lines can be taken back or corrected | `docs/WIKI.md` 7, 9 |
| Wiki | An agent reads the pages first | `bregma/setup/templates/en/AGENTS.md` |
| Meetings and the week | The outcomes are on Home, with how far their tasks are | `docs/WEEK.md` 3 |
| Meetings and the week | Skills: a one-page cheat sheet, then tasks, decisions and open questions after a yes, three outcomes a week | `docs/SETUP.md` 4; `bregma/setup/templates/en/skill-*.md` |
| Your own tools | An agent builds it, it shows up in Bregma, runs only after a yes, asks again when files change | `docs/TOOLS.md` 1, 4 |
| How it works | Plain text files. The page opens only on that computer. Rules, skills and commands for the agent | `docs/SPEC.md` 1, 7 (rules 1 and 2) |
| Where your data goes | No account, no tracking. Checks for updates only when asked to | `docs/SPEC.md` 7 (rule 11); `docs/UPDATE.md` 3 |
| Where your data goes | The Tasks page works without AI | `README.md`; `docs/TASKS.md` |
| Where your data goes | A wiki run sends the new document, the pages, `me.md` and `where-to-look.md`, only when started | `docs/WIKI.md` 5 (step 1), 11 |
| Where your data goes | A brief sends the task, files picked by code and `me.md`, only when started | `docs/BRIEFS.md` 4; `docs/SPEC.md` 7 (rule 11) |
| Where your data goes | An agent can look up what is open and the changes of seven days. The line with each message: page, task and names of changed files, off until set up | `docs/NOW.md` 1, 3, 4 |
| Where your data goes | Mail to tasks sends the text of new mails, off until set up | `docs/MAIL.md` 2, 3 |
| Where your data goes | Sync through git and the summary to Discord or Slack are off at first. A tool can do what its code does | `docs/SPEC.md` 7 (rule 11); `docs/TASKS.md` 9; `docs/SUMMARY.md` 1; `docs/TOOLS.md` 4 |
| **Where your data goes** | **The list is complete.** Look for new ways out in every release | `docs/SPEC.md` 7 (rule 11); the table in `README.md` |
| Good to know | No service, made for one person. The wiki and the briefs need Claude Code, the skills an agent | `README.md`; `docs/WIKI.md` 5; `docs/BRIEFS.md` 1 |
| Try it | What is needed, the three commands, "get me started" | `README.md`, Install; `docs/SETUP.md` 2, 4. **Run them** in an empty home when they changed |
| State | No code from others for now | `README.md`; `CONTRIBUTING.md` |
| State | Version and month | `data/bregma.json` here, the only place |
| State | Early. Tasks came first, the wiki, briefs, meetings, the week and own tools are newer | `CHANGELOG.md` |
| State | Missing: phone, Word files and recordings in the wiki, Windows | `docs/SPEC.md` 2 and 12; `docs/WIKI.md` 12; `README.md` |
| State | Mac and Linux, started from the terminal | `README.md` |
| State, the name | The bregma is where the frontal and parietal bones meet, and often the zero point for positions in the brain. Often, not always: some atlases set the depth elsewhere | No release changes it. Papers on stereotaxic surgery |
| Pictures | Look like the app does now | `uv run tools/pictures.py`, then look |
| Privacy page | The maker receives nothing from Bregma | `docs/SPEC.md` 7 (rule 11) |

## On GitHub and PyPI

`uv run tools/github.py` checks versions, links, commands and forbidden words. The rest has to be read.

| Where | Says | Changed in |
|---|---|---|
| Bregma's README, also on PyPI | What it is, install, update, where data goes, state | Bregma's repository, **before** a release |
| Picture in the README | Home | `docs/home.png` there |
| Description, link and topics of `bregma` | The words of the site's opening | `gh api -X PATCH repos/productskull/bregma` |
| Summary on PyPI | One line | `description` in Bregma's `pyproject.toml`, before a release |
| Front page of the organisation | The words of the site's opening, links to the site | `profile/README.md` in `productskull/.github` |
| Line and link of the organisation | The first line of Home | `gh api -X PATCH orgs/productskull` |
| Preview pictures of `bregma` and `website` | The words of the opening, Home | Settings of each repository, only in the browser |
