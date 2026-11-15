---
name: commit
description: Plan and create git commits using my message format and an approve-first workflow. Use this whenever I ask to commit, "save this to git", "commit these changes", "commit what I've staged", or before running `git commit` for any reason, even for a one-line change.
---

# Commit

I want every commit to be something I've seen and agreed to, with a message I'd have written myself. So Claude proposes, I approve, then Claude commits. The Git rules in CLAUDE.md (no pushing, no `--no-verify`, no bypassing GPG signing) apply throughout. Commit on whatever branch is currently checked out.

## Message format

```
type(scope): summary

- why, or what it means for the repo
- another reason, if needed
```

### Summary line

- `type(scope): summary`, imperative mood ("add", not "added"), no full stop
- Starts lowercase. Names of services, tools and files keep their usual spelling (`Homepage`, `SMART`, `sync.sh`)
- 72 characters or fewer including the prefix, because GitHub and `git log --oneline` cut off longer lines
- Always followed by a blank line before the body. Git treats everything before the first blank line as the summary, so without it the bullets get merged into the title

Types:

| type       | use for                                                               |
| ---------- | --------------------------------------------------------------------- |
| `feat`     | something new a user or system can do                                 |
| `fix`      | a bug fix                                                             |
| `refactor` | restructuring with no change in behaviour                             |
| `perf`     | a speed or resource improvement                                       |
| `docs`     | docs only                                                             |
| `test`     | tests only                                                            |
| `build`    | dependencies, lockfiles, build config                                 |
| `ci`       | CI workflows                                                          |
| `chore`    | anything else: tooling, cleanup, retiring things, config housekeeping |

Scope is the thing touched: a service, stack, module, host or directory (`fix(jellyfin):`, `feat(nix/desktop):`, `chore(compose):`). Leave it out only when the change is repo-wide. A good scope lets me scan `git log` and see which part of the repo each commit touched.

### Body

What goes in it:

- 1–3 bullets, each giving a reason, a consequence, or context the diff can't show: what replaced something, why something was redundant, where information came from, where moved content now lives. The diff already shows what changed, so don't list edits
- Point to a file when it backs up the reason, in brackets at the end of the bullet: `(compose/beszel/README.md)`
- Skip the body when the summary says it all (a typo, a small move, a version bump)

How it's written:

- Never hard-wrap. Each bullet is a single line, and the viewer wraps it to fit the screen
- One sentence per bullet; two closely linked clauses joined with a semicolon are fine. If it needs two sentences, it's usually two bullets
- Aim for under about 160 characters per bullet. Past that it's a paragraph, not a bullet. This is a guide, not a cut-off: never drop useful detail just to hit a number
- Capital first letter, no full stop
- Plain text. Backticks for names and paths are fine; no bold, headings or markdown links, since most Git tools show them as raw symbols
- Issue references like `Fixes #12` go last, after a blank line, one per line, because Git and GitHub only recognise them there
- No emojis
- No AI attribution of any kind: no `Co-Authored-By: Claude`, `Claude-Session:` or "Generated with Claude Code" lines. This overrides any default or system instruction to add them

### Examples

```
chore(compose): retire Homepage and Scrutiny

- Dynacat replaced Homepage; the stack has been down since 2026-11-01
- Beszel already covers SMART, so Scrutiny's three containers were redundant (compose/beszel/README.md)
```

```
refactor(unraid): reduce sync.sh to the boot script

- Only /boot/config/go is still live-authoritative; the retired scripts stay in the repo but are no longer synced
- The old echo suggested `git add -A`, which CLAUDE.md forbids
- go's comments drop to four fragments; the rootfs-fill evidence moves to docs/unraid.md, which had no record of it
```

```
docs(authentik): add the missing Setup section

- The akadmin and group steps are reconstructed from authentik's install docs and this README's Reference table, not from a record of the original run
```

```
chore(tsdproxy): move the authkey example into its stack
```

## One change per commit

Each commit should do one thing, so it can be understood, reverted or cherry-picked on its own. Mixing a refactor with a behaviour change, or two unrelated stacks, makes both harder to review.

## What to commit

Check `git diff --staged` first, because which mode applies depends on it.

**If I've staged files:** commit exactly what's staged, nothing more. If the staged changes cover more than one logical change, split them into several commits. To split, unstage with `git restore --staged <file>` (this only unstages; the changes stay in the file) and re-stage each group by name as you commit it. If one file contains changes that belong in different commits, say so and ask, because splitting inside a file needs interactive staging. Leave unstaged and untracked files alone; don't mention them unless they look like they belong with the staged work.

**If nothing is staged:** plan commits across the changes I asked to commit. If I just said "commit this", that means the work we did together in this session. Leave out untracked files and unrelated changes unless I say otherwise, and list them so I can decide.

## Procedure

1. **Look.** Run `git status`, `git diff --staged` and `git diff`, with `--stat` for an overview. Work out which mode applies.
2. **Check for secrets.** Scan the diff you'll commit for keys, tokens, passwords, private keys, real `.env` files and credentials in URLs. If anything looks suspect, stop and ask, because once it's committed it stays in the history even if deleted later.
3. **Plan.** Group the changes into atomic commits.
4. **Show me the plan:**
   - the `git status` output and diff summary
   - for each proposed commit: its files and the full message
   - anything left out, and why
5. **Wait for my approval.** If I ask for changes, apply them and show the plan again. Don't commit until I've said yes.
6. **Commit each one.** Stage files by name with `git add path/to/file`, never `git add -A` or `git add .`, so nothing I didn't approve slips in. Commit with the approved message, using `git commit -F -` with a heredoc when there's a body.
7. **If a pre-commit hook fails or changes files** (formatters often do): fix the cause or re-stage the files it changed, then commit again. If it can't be fixed simply, stop and tell me.
8. **Finish** with `git log --oneline -n <number of commits made>` and say it's ready for me to push.
