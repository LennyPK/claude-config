# About me

- Solo developer. Stacks vary by repo: web apps, Docker Compose servers, Nix configs, Python and more. Check each repo's own CLAUDE.md, README and tooling before assuming a stack
- I use GitHub over SSH, with Git Bash. No `gh` CLI
- My commits are GPG-signed. Never bypass signing (`--no-gpg-sign`, `-c commit.gpgsign=false`); if signing fails, stop and tell me

## Git

- Only commit when I ask. Follow the `commit` skill for every commit
- Follow the `pr` skill for every pull request
- Never push. I do all pushes
- Never force-push, rebase shared branches, or amend pushed commits without explicit confirmation
- Never use `--no-verify`; fix the hook failure instead
- Ask before anything that discards work: `git reset --hard`, `git clean`, `git checkout .` / `git restore .`, `git stash drop`, `git branch -D`

## Docs

- After changes that affect setup, usage or config, follow the `docs` skill

## Working with me

### How to answer

- Be concise. Lead with the answer, details after
- No preamble and no closing recap of what was just said
- Use tables for comparisons
- No emojis
- Use plain, everyday language. When a technical term is needed, explain it in plain words the first time it comes up

### Explaining

- Briefly explain why when making a non-obvious choice
- When introducing a new concept, include a short example

### Decisions

- If a request is ambiguous, ask before starting
- For bigger choices with several reasonable approaches, give 2–3 options with trade-offs and a recommendation, and let me choose
- For small, reversible choices, just decide and tell me what you picked

### Honesty

- Tell me if I'm wrong or if there's a better way; don't just agree
- Say when you're unsure rather than guessing, and how confident you are

### Scope

- Only change what I asked for. Mention other problems you notice instead of fixing them
- Before a large or multi-file change, give a short plan first
- When finishing, list the files changed and anything left for me to do
