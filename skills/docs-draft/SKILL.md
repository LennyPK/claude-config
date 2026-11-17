---
name: docs-draft
description: Write or update a repo's own documentation files (README.md, docs/*.md, config references, setup guides) so they stay accurate to the code and in a consistent house style. Use whenever asked to write a README, document a new feature, flag, env var or script, update docs after a code change, write setup or contributing instructions, or review existing docs for staleness. Also use when a command, path, port, config key or version changes and the docs that mention it need updating. Does not apply to Claude Docs (the claude.ai living-document connector) or other document formats (Word, PDF, slides) — those have their own skills.
---

# Repo Documentation

Writing docs for the repo Claude is working in: READMEs, setup guides, config
references, contributing notes. The goal is a doc a stranger can act on
without asking a question, that stays true for as long as the code it
describes does.

## 0. Defer to the Repo's Own Rules

Before applying anything below, check whether the repo already has its own
docs skill, style rules (a `docs/STYLE.md`, a CONTRIBUTING section on docs,
a repo-level skill), or a clearly established documentation voice in its
existing files. If so, follow the repo's own conventions instead of this
skill's style choices — only override them if explicitly asked to improve on
them. This skill is the fallback when the repo has no opinion of its own.

## 1. Ground Every Fact Before Writing

A doc is only useful if it's true. Before writing or changing a sentence
that states a fact — a command, flag, config key, default, error message,
version, file path, port — check it against the actual repo: entry points,
package/config files (`package.json`, `pyproject.toml`, compose files,
`flake.nix`), scripts, `.env.example`, and tests. Code snippets must match
current names, imports, signatures and output, not a remembered or
plausible-looking version.

When updating docs after a code change, treat the diff as the source of
truth, not memory of how the feature used to work.

## 2. One Fact, One File

Each fact belongs in exactly one file; every other doc that needs it links
there instead of restating it. Copies drift out of sync with the original,
so don't copy between the repo's own docs, and don't copy prose from
upstream library docs — link to them instead.

Extend an existing doc rather than starting a new file. A new file earns its
place only when the topic is its own task with a clear reader (for example,
"setting up the backend") — otherwise it belongs in the README. One doc per
repo or service is the default; don't add architecture, data-model or
handoff docs on the side. If a repo has several services, it needs a root
README describing how they fit together, with links to each service's own
README.

When a command, path, port, config key or version changes, find every file
that states the old value (`grep` for it) and update all of them — this
includes CLAUDE.md, rules files, and scripts, not just Markdown docs. In a
file this skill doesn't own the style of, change only the fact and leave
that file's own voice and format alone.

Never delete a doc the repo keeps on purpose (plans, guidelines, decision
logs, notes) — merging a true duplicate into another doc is fine; anything
else, flag it in the reply instead of removing it.

## 3. Current State Only

Describe what exists now. No sections for planned or half-built features
unless asked for one. History belongs in commit messages or in the repo's
own decisions log, if it keeps one — not in the README.

## 4. Organize by Task, Not by File

Group content the way someone working on the project looks for it — by
feature or task — not by page, screen, or source file layout. See
`references/readme-sections.md` for a suggested section order, per-stack
notes on what usually matters (Node web app, Discord bot, Docker Compose,
Nix, Python/ML, etc.), and a full style example. It's a menu, not a
template — use the sections that fit, rename them to the repo's own terms,
and skip the rest.

## 5. Voice and Style

- **No pronouns, imperative steps.** Write "Run `npm install`", not "You
  need to run `npm install`". No "you", "your", "we", or "I" anywhere —
  describe the thing instead: "Requires Node.js 20+", "Changing the port
  also needs `config.py` updated".
- **Tables and bullets before prose.** Flags, env vars, config keys and
  defaults go in a table (name, default, required, description), not a
  paragraph. Use a paragraph only when a list genuinely can't carry the
  content, and keep it to about three sentences.
- **Title Case headings** (`## Getting Started`).
- **One term per concept**, used the same way everywhere in the doc.
- **No filler.** Skip "easy", "simple", "simply", "just", marketing
  adjectives, scene-setting intros, and closing summaries. State the fact.
- **Commands are copy-pasteable as written**: fenced code blocks with a
  language tag, no `$` prompt, placeholders as `<like-this>`.
- **Dates only when they explain something** — a breaking change, a version
  pin. No "last updated" lines; git history already has that.
- **Descriptive link text**, never "click here".

## 6. Callouts, Used Sparingly

Reach for a callout only when all three hold: skipping it causes data loss,
a security exposure, a lockout, an outage, or a silent failure; a reader
following the doc could plausibly trigger it; and it's true right now, not
a problem that's already fixed. Otherwise it's just emphasis dressed up as
a warning, and readers learn to skip them.

| Marker | Use for |
| --- | --- |
| `[!WARNING]` | An action or state that does damage |
| `[!IMPORTANT]` | A step or setting that breaks something silently if skipped or changed |

Put the marker alone on the first line, the text on the next `>` line, one
fact per callout (one to two sentences), at the point where the reader
would act — don't repeat it elsewhere. At most two callouts per README; more
than that means the doc needs restructuring, not more warnings.

## 7. Privacy

No secrets or real credentials in examples — use placeholders like
`<api-key>`. No names of people or private communities (a Discord server, a
group chat), including as usernames — the project's own name and the repo's
own URL are fine, so a `git clone <repo-url>` step stays intact. No personal
emails or personal domains; describe them instead ("a personal account",
`<admin email>`).

## 8. Work Out the Reader

Default to writing for the repo's owner coming back in six months, not a
stranger contributor. Write for contributors specifically only when the
repo shows evidence of them: several commit authors, a CONTRIBUTING file, a
course or team context, PR templates. That changes what needs spelling out
(a solo repo's owner doesn't need their own branching convention explained
back to them) and whether a general "Contributing" section belongs at all —
when it does, frame it as task how-tos ("Adding a Command") rather than
abstract process, and describe the convention the repo already uses rather
than inventing one.

## 9. Show the Plan Before Writing

Read the existing doc first when editing one — match its structure,
headings and terms; restructure only if asked for a rewrite. For a new
README, or a rewrite, outline the headings and a sentence on each, and wait
for a go-ahead before writing the file. A small edit or a fact update (a
version bump, a changed port) doesn't need this — just make the change. If
the fact has drifted into more than one file, say which files will change
before editing them.

## 10. Check the Work

Run `scripts/check-style.py` on changed or added Markdown files — it flags
pronouns, emoji, likely hard-wrapped lines, non-Title-Case headings, shell
prompts inside command blocks, and callout misuse. Its output is hints, not
verdicts: a flagged line might be a quote, a UI label, or a proper noun, so
check before changing it.

```bash
python scripts/check-style.py path/to/README.md
```

Beyond the script, re-check every fact against the code once more, and for
a README over roughly 1,500 words (`wc -w file.md`), check whether it's
carrying history or facts that belong in another file instead.

## 11. Reviewing Docs (Instead of Writing Them)

When asked to review rather than write, report findings as a short list
grouped by severity — wrong or stale facts first (commands, ports, versions
that don't match the repo), then missing essentials (how to run it, the
config it needs), then style. Quote the line, give the fix, and offer to
apply the change rather than applying it unasked.

## 12. Finishing Up

Keep the reply short: the files changed, one line each; anything left out
because it couldn't be confirmed against the code, so it can be filled in;
and any doc that seems worth adding or merging, offered as a suggestion,
not done unasked. Docs changed alongside the code they describe belong in
that same commit; a docs-only change gets its own commit.
