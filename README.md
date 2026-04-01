# Release Notes Agent

An AI-powered CLI tool that transforms raw changelogs — commit logs, ticket lists, or bullet points — into polished, user-facing release notes.

## The Problem

PMs dread release notes. Every sprint ends the same way: someone exports a list of Jira tickets, copies a `git log`, and spends 30-60 minutes rewriting technical descriptions into something customers can understand. The result is often inconsistent — sometimes too technical, sometimes too vague, and always a bottleneck before the release goes out. Teams either ship late or skip release notes entirely, which means users don't know what changed.

## The Solution

Paste any raw changelog — commit messages, ticket titles, sprint notes, or plain bullet points — and get structured release notes with a clear title, TL;DR, user-facing features, bug fixes, and technical improvements. The agent writes for the end user first: benefits over implementation details, plain language over jargon.

## Demo

```
$ python release_notes_agent.py

==================================================
  📝 Release Notes Agent
  Paste a changelog, get polished release notes.
==================================================

Paste your raw changelog. This can be:
  - Commit log output (git log --oneline)
  - A list of Jira/Linear ticket titles
  - Bullet points describing what changed
  - Free-text notes from a sprint retro or planning doc

Type 'done' on a new line when finished:

fix: search results were returning stale cached data after index rebuild
feat: add CSV export to analytics dashboard
feat: team members can now @mention each other in comments
chore: migrate from Redis 6 to Redis 7
fix: notification badge count didn't reset after viewing
feat: dark mode support for the settings page
perf: dashboard charts now render 3x faster with virtualized rendering
done

Version label (e.g., v2.4.0) — press Enter to skip: v3.1.0

⏳ Generating release notes...

**v3.1.0 — Faster Dashboards, Smarter Search & Dark Mode**

**TL;DR**
This release makes dashboards significantly faster, fixes search reliability, and adds CSV exports, @mentions, and dark mode for settings.

**What's New**
- **Export analytics to CSV** — download any dashboard chart as a CSV file for offline analysis or stakeholder reports.
- **@mention teammates in comments** — type @ to tag a colleague and they'll get notified instantly. No more "hey, check this comment" on Slack.
- **Dark mode for settings** — the settings page now respects your dark mode preference. More pages coming soon.

**Bug Fixes**
- **Search results are now always fresh** — previously, search could return outdated results after a data re-index. Fixed.
- **Notification badge resets properly** — the unread count now clears when you view your notifications, instead of staying stuck.

**Under the Hood**
- Dashboard charts render ~3x faster using virtualized rendering. You'll notice the difference on pages with 10+ charts.
- Migrated from Redis 6 to Redis 7 for improved memory efficiency and stream support.

**Coming Next**
Dark mode is expanding to more pages in the next release.
```

## Setup

```bash
# Clone the repo
git clone https://github.com/mohit3647/release-notes-agent.git
cd release-notes-agent

# Install dependencies
pip install -r requirements.txt

# Add your OpenAI API key
cp .env.example .env
# Edit .env and paste your key

# Run the agent
python release_notes_agent.py
```

## Tech Stack

- **Python** — simple, single-file CLI
- **OpenAI GPT-4o** — generates context-aware, audience-appropriate release notes
- **python-dotenv** — secure API key management

## Tradeoffs and Decisions

| Decision | Why |
|----------|-----|
| GPT-4o over GPT-4o-mini | Release notes need nuance — rewriting "fix: stale cache invalidation on index rebuild" as a user-facing sentence requires understanding what the user cares about, not just summarizing |
| Free-text input over structured form | Changelogs come in wildly different formats — commit logs, ticket exports, Slack summaries. Free text accepts all of them without forcing reformatting |
| Single-file architecture | One script, no framework overhead. Easy to read, fork, and extend |
| Optional version label | Some teams version rigorously, others don't. Making it optional keeps the tool useful for both |
| Benefit-first writing style | "You can now export to CSV" lands better than "Added CSV export functionality to the analytics module." The prompt enforces this |

## What I Learned

- The biggest quality lever is the prompt instruction to lead with *what the user can now do*, not *what the team built*. Without that instruction, the model defaults to parroting the commit message in slightly nicer words. Framing it as a benefit forces a real rewrite.
- Separating "What's New" from "Under the Hood" solves a real problem: stakeholders want to see features, engineers want to see infra changes, and mixing them together serves neither audience.
- Accepting messy input is a feature. The agent handles `git log --oneline` output just as well as polished bullet points — which means engineers can run it directly without PM involvement, and PMs can edit the output instead of writing from scratch.

## Next Steps

- [ ] Accept `git log` output directly via `--from-git` flag (pipe in commit history)
- [ ] Support multiple output formats: Markdown, HTML, Slack-formatted, and plain text
- [ ] Add audience selector (technical vs. non-technical) to adjust tone and detail level
- [ ] Integrate with GitHub Releases API to publish notes directly

---
Built by Mohit Pole | [LinkedIn](https://www.linkedin.com/in/mohitpole/)
