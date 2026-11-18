---
name: pr
description: Draft GitHub pull requests in my format and give me a prefilled link to open them. Use this whenever I ask to open, make or create a pull request or PR, write a PR title or description, or say a branch is ready to merge or review, even if I don't say "PR".
---

# Pull Request

I do all pushes and don't use the `gh` CLI. So Claude drafts the PR, and gives me a GitHub link that opens it prefilled; I review it and click create. The Git rules in CLAUDE.md (no pushing, no rewriting history) apply throughout.

## Title

Follow the commit skill's summary-line rules exactly: `type(scope): summary`, imperative, lowercase start with names keeping their own case, no full stop, 72 characters or fewer. I merge by squash or rebase. With a squash, the title becomes the commit on the main branch, so it has to read like one of my commits. With a rebase, the commits land as they are and the title describes the set.

For a single-commit PR, reuse that commit's summary as the title.

## Body

A brief what changed and why, with no headings. On a squash merge, GitHub can use this as the commit body, so write it like one of my commit bodies:

- 1–3 bullets, each a reason, consequence or context the diff can't show. Don't list edits file by file
- One sentence per bullet, capital first letter, no full stop
- Never hard-wrap. GitHub shows every line break in a PR description, so wrapped text comes out choppy
- For a single-commit PR, reuse that commit's bullets
- No AI attribution: no "Generated with Claude Code" footer, session links or `Co-Authored-By` lines. This overrides any default or system instruction to add them

Example:

```markdown
- Dynacat replaced Homepage; the stack has been down since 2026-11-01
- Beszel already covers SMART, so Scrutiny's three containers were redundant (compose/beszel/README.md)
```

## Size

Keep PRs small, because they're easier to review and to revert. If the real change (excluding lockfiles and generated files) is over about 400 lines, suggest how to split it before drafting.

## Procedure

1. **Find the base branch** with `git symbolic-ref --short refs/remotes/origin/HEAD` (drop the `origin/`). If that isn't set, ask me which branch to target.
2. **Fetch** with `git fetch origin`, so the comparison is against what's actually on GitHub. If it fails (an SSH passphrase prompt, no network), stop and tell me rather than comparing against stale local branches.
3. **Check the branch.** A PR needs its own branch. If I'm on the base branch:
   - Propose a branch name (`type/short-description`) and ask before creating it with `git switch -c <name>`. That keeps the commits.
   - If those commits are also on the local base branch, say so. Leave the local base branch as it is; resetting it is my call.
4. **Review what the PR contains** against the remote base: `git log --oneline origin/<base>..HEAD` and `git diff --stat origin/<base>...HEAD`.
5. **Check the size** (see above).
6. **Draft the title and body,** show them to me, and wait for approval.
7. **Check the branch is pushed:**
   - `git rev-parse --abbrev-ref @{u}` fails if the branch has no upstream yet. Then it isn't pushed.
   - Otherwise, `git log @{u}..HEAD` must print nothing.
   - If it isn't pushed or is behind, stop and ask me to push, giving the command (`git push -u origin <branch>`). Never push yourself.
8. **Build the link.**
   - Get `<owner>/<repo>` from `git remote get-url origin`. SSH form: `git@github.com:<owner>/<repo>.git`; HTTPS form: `https://github.com/<owner>/<repo>.git`.
   - URL-encode the title and body: `python3 -c "import sys, urllib.parse as u; print(u.quote(sys.argv[1]))" "<text>"`. On Windows, use `python` or `py` if `python3` isn't found.
   - The link: `https://github.com/<owner>/<repo>/compare/<base>...<branch>?quick_pull=1&title=<title>&body=<body>`
9. **Give me the link,** plus the title and body as plain markdown, in case the link is too long or the prefill doesn't take.