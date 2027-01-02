<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Investor Relations Agent: See what your SAFEs and notes leave you after the next round. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Investor Relations: know what you give away before you raise

AI agent skill for any AI assistant or agent.

<h3>See what your SAFEs and notes leave you after the next round.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/investor-relations-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of dilution.py on an invented company: each founder goes from 45 percent to 21, 27.8 or 30.3 percent, depending on the value of the next round." width="100%"></picture></p>

</div>

**Investor Relations Agent** is a free, open-source AI agent skill. It shows what your SAFEs and notes leave you after a round, writes the monthly update with a source on every number and prepares honest answers to hard questions. It never contacts investors. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The number that hurts</h3>

<img align="right" src="assets/row-1.svg" alt="The number that hurts: quoted from the worked example" width="470">

It says in points and money where your share went, not only what the new investor takes.

<br clear="all">

<h3>A source on every figure</h3>

<img align="right" src="assets/row-2.svg" alt="A source on every figure: quoted from the worked example" width="470">

The monthly update gives each number its month, the one before it and where it came from.

<br clear="all">

<h3>Misses are in the update too</h3>

<img align="right" src="assets/row-3.svg" alt="Misses are in the update too: quoted from the worked example" width="470">

A slipped plan is stated with its reason, so the update reads as honest.

<br clear="all">

<h3>A real ask for the investors</h3>

<img align="right" src="assets/row-4.svg" alt="A real ask for the investors: quoted from the worked example" width="470">

The update ends with a specific ask and a next month, so readers know how to help.

<br clear="all">

**What it won't do:** the finance model or cash plan (use the [Finance Manager Agent](https://github.com/bhaweshtibrewal/finance-manager-agent)) or press and public announcements (use the [Communications Manager Agent](https://github.com/bhaweshtibrewal/communications-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Investor Relations agent helps a founder who raises money without a finance person. It drafts. The founder sends.

1. **What a cap costs.** Each holder's share after a round at three valuations, with SAFEs, notes and the option pool.
2. **Before you sign another one.** The same table with and without it, and the lines a lawyer should read.
3. **Monthly investor update.** The same numbers each month, wins, misses and one ask.
4. **Claim check.** Each claim with its source, each growth word with its base.
5. **Hard questions.** True answers with their proof, "not yet" among them.
6. **Ready to raise?** What is there, what is missing and a list for the data room.
7. **Funds from public sources.** Their own words, stage and companies like yours.
8. **Drafts for a first mail and a milestone note.** Never sent by the agent.
9. **Round terms in plain words.** With links to the standard documents.

Not legal, tax or investment advice.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/investor-relations-agent
cd investor-relations-agent/skills/investor-relations-agent/scripts/sample
python3 ../dilution.py captable.csv --raise 3m --pre 6m,12m,18m --pool 10 | head -13
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/investor-relations-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only investor-relations-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by
every crew member) and `.crew/investor-relations-agent.md` if they exist, asks at most 3 short questions with defaults
and offers to save the answers. They are which topics must never leave the company, where the cap table is and which
numbers went into the last update. Skip any question, or say "reconfigure" later. No secrets are stored, only
environment variable names.

## How it works

1. The skill is one folder: `skills/investor-relations-agent/SKILL.md` plus 7 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Only real figures with a date and a source. A gap is `[DATA NEEDED]` with the person who has it. Never round up.
- The misses are always in the update. So are the same numbers as last month.
- A growth word needs its base: "doubled, from 2 to 4".
- Test accounts of the team are never users.
- Ask once for the topics that must never leave the company. Check every draft against that list.
- Never name an advisor, partner, customer or investor who did not agree.
- Nothing is sent, uploaded or shared by you. No contact with an investor.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Are we ready to start talking to pre-seed investors? What is missing?"
- "Build our investor metrics pack from this month's numbers."
- "Draft our investor narrative. Only claims we can back."
- "List what should go in our data room and where each item lives."
- "What hard questions will investors ask, and what are our honest answers?"
- "Which funds back companies like ours? Public sources only."
- "Draft this month's update to our angels."
- "What does a valuation cap mean for us?"

## Example prompts

```text
Draft this month's investor update from the product report and last month's accounts. Our confidential topics are listed in notes/confidential.md.

Build an investor research tracker of seed funds that back developer tools. Public sources only, with thesis quotes and dates.

Explain valuation cap, discount and pro rata in plain words, then show me the dilution if we raise 500,000 at 4,500,000 pre-money.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`dilution.py` gives the same results as the three worked examples in Y Combinator's SAFE user guide. It does not count pro rata rights,
side letters or tax. It is not legal or investment advice.

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Investor Relations Agent is one folder in the open Agent Skills format (`skills/investor-relations-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/investor-relations-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install investor-relations-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/investor-relations-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only investor-relations-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/investor-relations-agent
mkdir -p ~/.agents/skills && cp -R investor-relations-agent/skills/investor-relations-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Investor Relations Agent?

Investor Relations Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It keeps an early-stage company investor-ready with a readiness checklist, real-data metrics, a sourced narrative and honest hard-question answers. It never contacts investors.

### Does Investor Relations Agent work with my AI assistant?

Yes. Investor Relations Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Investor Relations Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Investor Relations Agent installed?

Run `npx skills add bhaweshtibrewal/investor-relations-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Investor Relations Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install investor-relations-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/investor-relations-agent
/plugin install investor-relations-agent@investor-relations-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/investor-relations-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/investor-relations-agent
cp -R investor-relations-agent/skills/investor-relations-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/investor-relations-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/investor-relations-agent/SKILL.md          the workflow (Agent Skills format)
skills/investor-relations-agent/references/       playbooks, templates and checklists
skills/investor-relations-agent/scripts/   the script the skill runs, with sample data beside it
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
python3 tests/run_all.py   # the tests: standard library only, no network
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/investor-relations-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/investor-relations-agent/issues/new?template=agent-got-it-wrong.yml&agent=Investor%20Relations%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/investor-relations-agent/edit/main/skills/investor-relations-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Investor Relations Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
