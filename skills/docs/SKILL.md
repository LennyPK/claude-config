---
name: docs
description: "Write, rewrite, update and review repo documentation in my house style and scope: READMEs, per-service READMEs and other project docs. Use this whenever creating or editing a README or project doc, whenever asked for docs or a docs review, and after any code change that alters setup steps, commands, config, env vars, ports, paths or versions, even if docs weren't mentioned, so stale facts get fixed in the same change. The style rules don't apply to CLAUDE.md, rules files, skill files or code comments, but stale facts in those files still get corrected."
---

# Docs

Docs exist so the reader finds the one fact they came for and can trust it. Left alone, Claude already checks facts against the code well, but writes about twice as much as wanted, adds docs nobody asked for, and slips into "you". So this skill is mostly about scope and house style: spend effort there, not on extra verification passes.

## Precedence

- If the repo has its own docs skill, rules file or established doc style, follow that instead, unless asked to improve on it
- When editing an existing doc, match its structure, headings and terms. Restructure only when asked for a rewrite

## Workflow

1. **Read the repo.** Entry points, package and config files (`package.json`, `pyproject.toml`, compose files, `flake.nix`), scripts, `.env.example`, existing docs. `references/readme-sections.md` lists what usually matters per stack
2. **Work out the reader.** Default to the owner in six months. Write for contributors only when the repo shows them: several commit authors, a CONTRIBUTING file, PR templates, a course or team context
3. **Outline first** for a new README or a rewrite: headings plus a few words each, then wait for a go-ahead. When no one is there to answer, put the outline in the reply and carry on. Small edits and fact updates need no outline
4. **Draft** with only the sections that apply. `references/readme-sections.md` has a suggested order and a style sample; most READMEs need four or five sections
5. **Lint.** Run `scripts/check_style.py` from this skill's folder on every README or doc written or rewritten. Use `python3`, or `python` or `py` on Windows. Its output is hints: quoted text, UI labels and proper nouns can be false positives
6. **Size check.** A README over about 1,500 words (`wc -w`) is probably carrying history or facts that belong elsewhere

## Keeping Facts in One Place

Copies go stale, so:

- Each fact lives in one file; other docs link to it. Don't copy between docs or from upstream docs
- Replace copies of code, config or data classes inside a doc with a pointer to the source file
- Before linking to an existing doc, check it's accurate. Fix its stale facts first, in that file's own format
- Extend an existing doc rather than creating one. A new file needs a reason: a topic that's its own task with a clear reader (setting up a backend, say). Otherwise suggest it in the reply instead of writing it
- Multi-service repos: each service has its own README. The root README says how the services fit together and links each one with a one-line description
- When a command, path, port, env var or version changes, `grep` for the old value and update every file that states it, including CLAUDE.md, rules files, scripts and code comments. In files this skill doesn't style, change the fact only and keep that file's own voice and format. These updates are part of the change, so make them and list every file touched
- Don't delete docs the repo keeps on purpose (plans, guidelines, notes), even during a rewrite. When two docs duplicate each other, keep the one that's the natural home and replace the copy with a link. Otherwise flag it in the reply

## Content

- Describe what exists now. No sections for planned features unless asked, and no history: that belongs in commit messages, or in a decisions log if the repo already keeps one
- No dates: no "last updated", "as of", review dates or release dates. Git history already records when things changed. A changelog the repo already keeps stays in its own format
- Don't make things up. Leave out anything that can't be confirmed from the repo, and list it in the reply
- A step the Getting Started path needs to actually work — creating a database table, a data directory, loading `.env` — belongs in Setup even if the app doesn't do it automatically. Leaving it out isn't the same as not inventing a fact: it means the documented steps don't produce a running app. Before finishing, check that the steps as written would actually take a clean clone to working, not just that each individual fact is correct in isolation
- Minimum versions (`Node.js 20+`), not lists of versions. Take them from the repo (`engines`, `.nvmrc`, `pyproject.toml`, Gradle toolchain) where it sets one
- Group content by feature or task, the way someone working on the project looks for it, not by page, screen or file
- Contributing sections are task how-tos ("Adding a Command", "Adding a Migration"). General guidance (branching, review, commit format) only when the repo has other contributors, describing the convention it already uses
- Don't change project conventions (commit format, tooling, licence) while editing docs unless asked

## Privacy

READMEs get published, so:

- No secrets or real credentials; use placeholders like `<api-key>` or `<discord-token>`
- No names of people or private communities (a Discord server, a group chat), including as usernames or share names
- No personal emails or domains; describe them ("a personal account", `<admin-email>`)
- The project's own identifiers are fine even when they contain a username: the repo URL, package names and app IDs. So `git clone` steps and `com.<owner>.<app>` stay intact

## Style

- Steps use the imperative: "Run `npm install`", not "You need to run `npm install`"
- No pronouns elsewhere ("you", "your", "we", "I"). Describe the thing instead: "Requires Node.js 20+", "Changing the port also needs `config.py` updated". Prefer these short subject-less statements over passive voice
- Bullets and tables first. A paragraph only when a list can't carry it, three sentences at most, sentences under about 25 words
- Options, flags, env vars and defaults go in tables, not prose
- Title Case headings (`## Getting Started`). Code names and brand names keep their own case (`## Adding a shadcn/ui Component`)
- No emoji, including as section or line markers. No hard-wrapped prose: one line per paragraph or bullet
- Lead with the answer. No "easy", "simple", "simply" or "just"; no marketing adjectives, intros or closing summaries
- Commands go in fenced blocks with a language tag, copy-pasteable as-is: no `$` prompts, placeholders as `<like-this>`

## Callouts

Callouts lose their force when overused. Use one only when all three hold:

- ignoring it causes data loss, a security exposure, a lockout, an outage or a silent failure
- a reader following the doc could plausibly trigger it
- it's true now, not a problem that's been fixed

Types:

- `[!WARNING]`: an action or state that does damage
- `[!IMPORTANT]`: a step or setting that breaks something silently if skipped or changed

At most two per README, one fact each in 1–2 sentences, placed where the reader acts and never repeated. Marker alone on the first line:

```markdown
> [!WARNING]
> `./data/quotes.db` holds all saved quotes. Back it up before deleting the `data` folder.
```

## Commits

Docs updates go in the same commit as the change they describe. Docs-only changes get their own `docs(scope): …` commit.

## Reviewing Docs

Report only issues that affect correctness, safety or understanding, as a short list grouped by severity:

1. Wrong or stale facts (commands, ports, versions that don't match the repo)
2. Missing essentials (how to run, required config)
3. Style

Quote the line and give the fix. Offer to apply the changes rather than applying them unasked.

## Reply After Writing

Keep it short:

- Files changed, one line each
- Anything left out because it couldn't be confirmed, so it can be filled in
- Any doc that seems worth adding, merging or deleting, as a suggestion only
