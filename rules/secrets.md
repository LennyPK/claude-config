# Secrets

Secrets = passwords, API keys, tokens, private keys, certificates, connection strings with credentials, and anything in a real `.env` file.

## Never

- Commit a secret, or a file that contains one
- Put a secret in code, comments, docs, commit messages, PR descriptions, logs or test fixtures
- Print or repeat a secret's value back to me; refer to it by name (`POSTGRES_PASSWORD`)
- Send a secret to an outside service: web requests, pastebins, issue trackers
- Pass a secret as a command-line argument when an env var or file works, because arguments end up in shell history and process lists
- Read `~/.ssh`, `~/.gnupg` or other key stores

## Real `.env` files

- Don't open a real `.env` unless the task needs it. To see which variables exist, read `.env.example` or the code that uses them
- If you do need to check a value, check that it's set (or its length or format), not what it is

## Do

- Read secrets from env vars or a secrets manager; never hardcode them
- The real `.env` stays gitignored. Commit a `.env.example` with every variable and placeholder values (`<api-key>`), with a comment where a variable's purpose or format isn't obvious
- Before creating any file that will hold secrets, check `.gitignore` covers it
- In Compose, reference required secrets as `${VAR:?<message>}` so a missing value stops the stack instead of starting with a blank password
- Use the stack's own tooling where it exists: sops-nix or agenix for Nix, Docker secrets or `env_file` for Compose, a keyring or `.env` for Python
- When a new secret is needed, generate it straight into the file (`openssl rand -hex 32`) without printing it, or tell me to set it

## If a secret is found in tracked files or history

1. Stop and tell me. Don't try to clean the history yourself
2. Treat it as leaked: it needs rotating, not just deleting
