---
title: "Bregma"
type: bregma
build:
  publishResources: false   # only the resized webp copies are published
description: "An app for product managers that runs on your own computer: tasks, notes and a wiki with sources, in one folder of plain files."
image: "/img/share-bregma.png"
hero:
  eyebrow: "Bregma"
  title: "Tasks, notes and a wiki with sources, *in a folder you own*."
  lead: "Bregma is an app for product managers that runs on your own computer. You see your work in the browser, and your AI agent works with the same files, so you don't have to explain everything again in each new chat."
  cta_primary:
    label: "Get it on GitHub"
    url: "https://github.com/productskull/bregma"
  cta_secondary:
    label: "Where your data goes"
    url: "#data"
  note: "Free and open source (Apache-2.0), for Mac and Linux. Early, and used by one person so far: me."
shot:
  name: "shot-home"
  alt: "Bregma's Home page in the browser, with an overview of open tasks and the wiki"
  caption: "Home, with the tasks and the wiki at a glance. All data in the pictures is invented."
---

{{% section eyebrow="The problem" title="Everything is somewhere else" %}}
<div class="prose">

Your tasks are in one tool, your notes in another and the decisions in a third. What people told you is in your head, or in a chat you can't find any more.

An AI assistant could help with a lot of this. But every new chat starts from zero, and you explain your people, your projects and last week's decision once more.

</div>
{{% /section %}}

{{% section id="what" tint="true" eyebrow="What it does" title="Tasks" %}}
{{% split %}}
Each task is one small file. Bregma shows them as a list or a board, with filters, your own order and views you can change and save.

- **Dates bring tasks back.** A task in the backlog moves up by itself when it is due within seven days.
- **Mail can become tasks.** If you set it up, Bregma reads your mailbox and turns mails that ask you for something into tasks. It changes nothing in the mailbox, and you decide how important each new task is.

<!--split-->

{{< shot name="shot-tasks" alt="Bregma's Tasks page as a board with the columns To do, In progress, Waiting and Done" caption="This week as a board." >}}
{{% /split %}}
{{% /section %}}

{{% section eyebrow="What it does" title="Wiki" %}}
{{% split flip="true" %}}
You put in documents, notes and meeting transcripts. When you press a button, Claude Code, an AI agent from Anthropic, reads them and writes short pages about your people, projects and products.

- **Every line leads to its source.** One click opens the original, which is kept unchanged.
- **You see every change.** A feed shows what each document changed and the words behind it. You can take a line back or say what is wrong.
- **Your agent starts here.** It reads the pages first instead of all your documents again.

<!--split-->

{{< shot name="shot-wiki" alt="A wiki page about a project, with small numbers behind each line and one source open beside it" caption="A page about a project, with the source of one line open beside it." >}}
{{< shot name="shot-feed" alt="The feed of the wiki: one document changed several lines, an old line is struck through above the new one, each with its quote and an Undo button" caption="The feed: what one document changed, with the words behind each line." >}}
{{% /split %}}
{{% /section %}}

{{% section tint="true" eyebrow="What it does" title="Meetings and the week" %}}
{{% split %}}
Bregma comes with written instructions, called skills, for an agent such as Claude Code. You ask in your own words, and the agent works with your files.

- **Before a meeting:** a one-page cheat sheet about the people and topics, from your notes, tasks and wiki.
- **After a meeting:** give it your notes or the transcript. It lists tasks, decisions and open questions, and writes them down after your yes.
- **Once a week:** look back, then choose three outcomes for the next week and what will not happen.

<!--split-->

<div class="mock-card" aria-label="Example of a cheat sheet, with invented data">
  <div class="mock-card-title">Import pilot, with Noor Haddad</div>
  <dl class="mock-rows">
    <dt>Why</dt><dd>Agree whether ten more clubs join the pilot</dd>
    <dt>Know this</dt><dd>Seven of eight clubs still take part. An import takes 40 minutes, the goal was 15.</dd>
    <dt>Ask first</dt><dd>What made the eighth club stop?</dd>
    <dt>Open</dt><dd>Noor has been waiting for your answer on the price since 18 December</dd>
  </dl>
</div>
<p class="mock-note">Part of a cheat sheet. People and numbers are invented.</p>
{{% /split %}}
{{% /section %}}

{{% section eyebrow="What it does" title="Your own tools" %}}
{{% split flip="true" %}}
When you need a small report or check that Bregma doesn't have, describe it to your agent. It builds the tool in your folder, and the tool shows up in Bregma beside everything else.

A tool runs only after your yes. If its files change, Bregma asks you again.

<!--split-->

<div class="mock-card" aria-label="Example of a tool, with invented data">
  <p class="mock-quote">Build a tool for Bregma that shows what I have been waiting for longest.</p>
  <div class="mock-card-title">Waiting longest</div>
  <dl class="mock-rows">
    <dt>19 days</dt><dd>Legal review of the import terms, from Kim</dd>
    <dt>12 days</dt><dd>Numbers for the pilot, from Ravi</dd>
    <dt>4 days</dt><dd>Date for the visit at Northfield, from Noor</dd>
  </dl>
</div>
<p class="mock-note">What you ask for, and the card it becomes. Invented data.</p>
{{% /split %}}
{{% /section %}}

{{% section id="how" tint="true" eyebrow="How it works" title="One folder, two ways in" %}}
<div class="grid-3">
<div class="feature-card"><h3 class="feature-card-title">A folder on your computer</h3><p class="feature-card-text">Tasks, notes and wiki pages are plain text files. You can open them in any editor, and they are still yours if you stop using Bregma.</p></div>
<div class="feature-card"><h3 class="feature-card-title">You use the browser</h3><p class="feature-card-text">Bregma runs on your computer and shows the folder as a web page. Only that computer can open it.</p></div>
<div class="feature-card"><h3 class="feature-card-title">Your agent uses the files</h3><p class="feature-card-text">An AI agent such as Claude Code works in the same folder. Bregma gives it rules, skills and commands for that.</p></div>
</div>
{{% /section %}}

{{% section id="data" eyebrow="Your data" title="Where your data goes" lead="Your files stay in your folder. The parts that use AI send text to Claude, the AI made by Anthropic." %}}
<div class="grid-2">
<div class="feature-card">
<h3 class="feature-card-title">Stays on your computer</h3>
<ul>
<li>All your files: tasks, notes, sources and wiki pages</li>
<li>The web page, which cannot be opened from another device</li>
<li>No account and no tracking. Bregma checks for updates only when you ask it to</li>
</ul>
<p class="feature-card-text">The Tasks page works completely without AI.</p>
</div>
<div class="feature-card">
<h3 class="feature-card-title">Goes to Claude</h3>
<ul>
<li><strong>A wiki run</strong> sends the new document, your wiki pages and, if you keep them, your notes about yourself and about where to look things up. It runs only when you start it</li>
<li><strong>An agent</strong> such as Claude Code sends what it reads in the folder while it works for you. If you use an agent from another company, the text goes there instead</li>
<li><strong>Mail to tasks</strong> sends the text of new mails from the mailbox you choose, each time it runs. It is off until you set it up</li>
</ul>
</div>
</div>
<div class="prose">

Two more things are off until you turn them on: syncing your tasks, or the whole folder, with another computer through your own git repository, and sending a summary of your tasks to your Discord or Slack. A tool you add can do whatever its code does, so look at it before you say yes.

If you want to use Bregma at work, check first what your employer allows you to send to an AI service.

</div>
{{% /section %}}

{{% section tint="true" eyebrow="Limits" title="What it is not" %}}
<div class="grid-3">
<div class="feature-card"><h3 class="feature-card-title">Not an online service</h3><p class="feature-card-text">There is nothing to sign up for, and I don't get your data.</p></div>
<div class="feature-card"><h3 class="feature-card-title">Not a team tool</h3><p class="feature-card-text">One person, one folder. Nobody else sees it unless you share it yourself.</p></div>
<div class="feature-card"><h3 class="feature-card-title">Not an AI of its own</h3><p class="feature-card-text">The wiki needs Claude Code, with your own Claude account. Meetings, the week and building tools need it or a similar agent.</p></div>
</div>
{{% /section %}}

{{% section id="try" eyebrow="Try it" title="Three commands in the terminal" %}}
{{% split %}}
You need a Mac or Linux and [uv](https://docs.astral.sh/uv/), a small program that installs Bregma. For the wiki and the skills you also need [Claude Code](https://claude.com/claude-code).

The second command asks a few questions and shows what it will create before it writes anything. The third opens Bregma in your browser.

After that, start Claude Code in the folder and say "get me started". It asks who you are and what you work on, and fills the wiki with you.

<!--split-->

```bash
uv tool install bregma
```

```bash
bregma setup ~/my-workspace
```

```bash
bregma open ~/my-workspace
```
{{% /split %}}
{{% /section %}}

{{% section id="state" tint="true" eyebrow="How far it is" title="What works and what is new" %}}
{{% split %}}
I build Bregma for my own work, and so far I am the only one who uses it. I don't take code from others for now. But if you tried it, or you have the same problem and solved it differently, I'd like to hear from you.

<p><a class="btn btn-outline" href="mailto:seb@froschlabs.com?subject=Bregma">Email me about Bregma</a></p>

**The name:** the bregma is the point on top of the skull where the frontal and parietal bones meet. It is a place where things come together.

<!--split-->

<div class="status-box">
<dl class="facts">
<dt>Version</dt><dd>{{< bregma version >}}, {{< bregma month >}}</dd>
<dt>In use</dt><dd>Tasks and mail to tasks, with my own data since December 2026</dd>
<dt>New</dt><dd>Wiki, meetings, the week and own tools. Built and tested with invented data, not yet proven in daily work</dd>
<dt>Missing</dt><dd>Use on the phone, Word files and recordings in the wiki, Windows</dd>
<dt>Runs on</dt><dd>Mac and Linux. You start it from the terminal</dd>
<dt>Licence</dt><dd>Apache-2.0. The <a href="https://github.com/productskull/bregma">code is on GitHub</a></dd>
</dl>
</div>
{{% /split %}}
{{% /section %}}
