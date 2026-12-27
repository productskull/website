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
  lead: "Bregma is an app for product managers. It runs on your own computer and shows your work in the browser. Your AI agent works with the same files, so you can stop introducing it to your colleagues every time you open a new chat."
  cta_primary:
    label: "Get it on GitHub"
    url: "https://github.com/productskull/bregma"
  cta_secondary:
    label: "Where your data goes"
    url: "#data"
  note: "Free and open source (Apache-2.0), for Mac and Linux. Still early, so things change."
shot:
  name: "shot-home"
  alt: "Bregma's Home page in the browser, with an overview of open tasks, the outcomes of the week and the wiki"
  caption: "Home, with the tasks, the week and the wiki at a glance. The company and all data in the pictures are invented."
---

{{% section eyebrow="The problem" title="Where did we decide that?" %}}
<div class="prose">

Your tasks are in one tool and your notes in another. The decision you need is in a third, or in a chat you can't find any more, or only in your head.

An AI assistant could help if it knew any of this. Instead you open a new chat and explain the project, the people and last week's decision all over again.

</div>
{{% /section %}}

{{% section id="what" tint="true" eyebrow="What it does" title="Tasks" %}}
{{% split %}}
Each task is one small file. Bregma shows them as a list or a board, and you can filter them, put them in your own order and save the views you keep coming back to.

- **You can put things off properly.** Leave a task in the backlog with a date, and it moves up by itself in the week before. The day you plan to work on something and the day it's due are two dates, so only a real deadline turns red.
- **You can come back to a task cold.** Press a button and Claude Code tells you where it stands and what to do first, from its note and the files it names. Tasks that are clear already are left alone.
- **Emails can become tasks.** If you set it up, Bregma reads your mailbox and turns emails that ask you for something into tasks. It changes nothing in the mailbox, and how important each one is stays your call.

<!--split-->

{{< shot name="shot-tasks" alt="Bregma's Tasks page as a board with the columns To do, In progress, Waiting and Done" caption="This week as a board." >}}
{{% /split %}}
{{% /section %}}

{{% section eyebrow="What it does" title="Wiki" %}}
{{% split flip="true" %}}
You put in documents, notes and meeting transcripts and press a button. Claude Code reads them and writes short pages about your people, projects and products.

- **You can check it.** Every line leads to its source, and one click opens the original, which is kept unchanged.
- **You can overrule it.** A feed shows what each document changed and the words behind it. If a line is wrong, undo it or say what it should be.
- **Your agent reads it too.** It starts with these pages, so it doesn't have to go through all your documents again.

<!--split-->

{{< shot name="shot-wiki" alt="A wiki page about a project, with small numbers behind each line and one source open beside it" caption="A page about a project, with the source of one line open beside it." >}}
{{< shot name="shot-feed" alt="The feed of the wiki: one document changed several lines, an old line is struck through above the new one, each with its quote and an Undo button" caption="The feed: what one document changed, with the words behind each line." >}}
{{% /split %}}
{{% /section %}}

{{% section tint="true" eyebrow="What it does" title="Meetings and the week" %}}
{{% split %}}
Bregma comes with skills for Claude Code or a similar agent. You ask in your own words, and the agent works with your files.

- **Before a meeting,** it puts together a one-page cheat sheet about the people and topics from your notes, tasks and wiki.
- **After a meeting,** you give it your notes or the transcript. It lists the tasks, decisions and open questions, and saves them once you say yes.
- **Once a week,** you look back together, choose three outcomes for the next week and agree on what won't happen. The outcomes are on Home, with how far their tasks are.

<!--split-->

<div class="mock-card" aria-label="Example of a cheat sheet, with invented data">
  <div class="mock-card-title">Team pilot, with Noor Haddad</div>
  <dl class="mock-rows">
    <dt>Why</dt><dd>Agree whether ten more teams join the pilot. This one could not have been an email</dd>
    <dt>Know this</dt><dd>Seven of eight teams still take part. Each person saves 40 minutes a week, the goal was two hours.</dd>
    <dt>Ask first</dt><dd>What do people say when they keep a flagged meeting?</dd>
    <dt>Open</dt><dd>Noor has been waiting for your answer on the price since 18 December</dd>
  </dl>
</div>
<p class="mock-note">Part of a cheat sheet. People and numbers are invented.</p>
{{% /split %}}
{{% /section %}}

{{% section eyebrow="What it does" title="Your own tools" %}}
{{% split flip="true" %}}
Sooner or later you'll want a small report or check that Bregma doesn't have. Describe it to your agent, which builds it in your folder, and it shows up in Bregma next to everything else.

A tool runs only once you've said yes, and Bregma asks again if its files change.

<!--split-->

<div class="mock-card" aria-label="Example of a tool, with invented data">
  <p class="mock-quote">Build a tool for Bregma that shows what I have been waiting for longest.</p>
  <div class="mock-card-title">Waiting longest</div>
  <dl class="mock-rows">
    <dt>19 days</dt><dd>"Quick" legal check of the privacy terms, from Kim</dd>
    <dt>12 days</dt><dd>Numbers for the pilot, from Ravi</dd>
    <dt>4 days</dt><dd>Date for the visit to Maya's team, from Noor</dd>
  </dl>
</div>
<p class="mock-note">What you ask for, and the card it becomes. Invented data.</p>
{{% /split %}}
{{% /section %}}

{{% section id="how" tint="true" eyebrow="How it works" title="One folder, two ways in" %}}
<div class="grid-3">
<div class="feature-card"><h3 class="feature-card-title">A folder on your computer</h3><p class="feature-card-text">Tasks, notes and wiki pages are plain text files. Any editor opens them, and you keep them all if you stop using Bregma.</p></div>
<div class="feature-card"><h3 class="feature-card-title">You use the browser</h3><p class="feature-card-text">Bregma shows the folder as a web page. It runs on your computer, and only that computer can open it.</p></div>
<div class="feature-card"><h3 class="feature-card-title">Your agent uses the files</h3><p class="feature-card-text">Claude Code or a similar agent works in the same folder, with rules, skills and commands that come with Bregma.</p></div>
</div>
{{% /section %}}

{{% section id="data" eyebrow="Your data" title="Where your data goes" lead="Your files stay in your folder. The parts that use AI send text to Claude." %}}
<div class="grid-2">
<div class="feature-card">
<h3 class="feature-card-title">Stays on your computer</h3>
<ul>
<li>All your files: tasks, notes, sources and wiki pages</li>
<li>The web page, which can't be opened from another device</li>
<li>No account and no tracking. Bregma checks for updates only when you ask it to</li>
</ul>
<p class="feature-card-text">The Tasks page works completely without AI.</p>
</div>
<div class="feature-card">
<h3 class="feature-card-title">Goes to Claude</h3>
<ul>
<li><strong>A wiki run</strong> sends the new document, your wiki pages and, if you keep them, your notes about yourself and about where to look things up. It runs only when you start it</li>
<li><strong>A brief</strong> sends the task, the files that belong to it and your notes about yourself. It runs only when you start it, too</li>
<li><strong>An agent</strong> such as Claude Code sends what it reads in the folder while it works for you. It can also look up what you have open in Bregma and what you changed there in the last seven days. If you use an agent from another company, the text goes there instead</li>
<li><strong>A line with each message</strong> tells Claude Code which page and task you have open and which files you changed, so you don't have to. It is off until you set it up</li>
<li><strong>Mail to tasks</strong> sends the text of new emails from the mailbox you choose, each time it runs. It is off until you set it up</li>
</ul>
</div>
</div>
<div class="prose">

Two more things are off until you turn them on. You can sync your tasks, or the whole folder, with another computer through your own git repository, and you can have a summary of your tasks sent to your Discord or Slack. A tool you add can do whatever its code does, so look at it before you say yes.

If you want to use Bregma at work, check first what your employer allows you to send to an AI service.

</div>
{{% /section %}}

{{% section tint="true" eyebrow="Limits" title="Good to know before you try it" %}}
<div class="grid-3">
<div class="feature-card"><h3 class="feature-card-title">Nothing to sign up for</h3><p class="feature-card-text">There's no online service behind Bregma, and I don't get your data.</p></div>
<div class="feature-card"><h3 class="feature-card-title">Made for one person</h3><p class="feature-card-text">One person, one folder. Nobody else sees it unless you share it yourself.</p></div>
<div class="feature-card"><h3 class="feature-card-title">You bring the AI</h3><p class="feature-card-text">The wiki and the briefs need Claude Code, with your own Claude account. Meetings, the week and building tools need it or a similar agent.</p></div>
</div>
{{% /section %}}

{{% section id="try" eyebrow="Try it" title="Three commands in the terminal" %}}
{{% split %}}
You need a Mac or Linux and [uv](https://docs.astral.sh/uv/), a small program that installs Bregma. For the wiki, the briefs and the skills you also need [Claude Code](https://claude.com/claude-code).

The second command asks a few questions and shows you what it will create before it writes anything. The third opens Bregma in your browser.

After that, start Claude Code in the folder and say "get me started". It asks who you are and what you're working on, and fills the wiki with you.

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

{{% section id="state" tint="true" eyebrow="Where it stands" title="Early, and in the open" %}}
{{% split %}}
I build Bregma for my own work and share it as it grows. I'm not taking code from others for now, but I'd like to hear from you if you try it, or if you have the same problem and solved it differently.

<p><a class="btn btn-outline" href="mailto:seb@froschlabs.com?subject=Bregma">Email me about Bregma</a></p>

**Why it's called Bregma:** the bregma is the point on top of the skull where the frontal and parietal bones meet. Brain researchers often use it as 0,0,0, the point they measure positions in the brain from. So it's where things come together, and it's also where you start. I think work is like that too: a productive team is made of productive people, so Bregma starts with one.

<!--split-->

<div class="status-box">
<dl class="facts">
<dt>Version</dt><dd>{{< bregma version >}}, {{< bregma month >}}</dd>
<dt>State</dt><dd>Early. Tasks came first; the wiki, briefs, meetings, the week and your own tools are newer</dd>
<dt>Not there yet</dt><dd>Use on the phone, Word files and recordings in the wiki, Windows</dd>
<dt>Runs on</dt><dd>Mac and Linux. You start it from the terminal</dd>
<dt>Licence</dt><dd>Apache-2.0. The <a href="https://github.com/productskull/bregma">code is on GitHub</a></dd>
</dl>
</div>
{{% /split %}}
{{% /section %}}
