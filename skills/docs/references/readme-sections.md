# README Sections

A suggested order, not a template. Use the sections that fit the project, rename them to match the repo's terms, and drop the rest. Most READMEs need only four or five of these.

## Suggested Order

| Section                  | Include when                                           | Notes                                                                                                                                                 |
| ------------------------ | ------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Title + one-line summary | Always                                                 | What it is and what it does, in one or two sentences. No badges wall.                                                                                 |
| Features and Tech Stack  | The project does several distinct things               | Short bullets. Skip for single-purpose tools.                                                                                                         |
| Getting Started          | Always, unless trivial                                 | `### Prerequisites` (minimum versions only), `### Installation` (numbered imperative steps, copy-pasteable commands), then `### Configuration` below. |
| Configuration            | There are env vars, config files or flags              | Table: name, default, required, description. Link to `.env.example` rather than copying it.                                                           |
| Usage                    | Always                                                 | The commands or actions used day to day.                                                                                                              |
| How It Works             | The flow isn't obvious from the code                   | Short bullets on how the parts connect, with code paths.                                                                                              |
| Project Structure        | The layout isn't obvious from file names               | Tree in a code block, one short comment per entry worth explaining.                                                                                   |
| Development              | Tests, linting, builds or local tooling exist          | How to run tests, lint, build.                                                                                                                        |
| Deployment               | It is deployed somewhere                               | Steps or a link to the workflow file.                                                                                                                 |
| Contributing             | Recurring tasks exist, or there are other contributors | Task how-tos ("Adding a Command"). General guidance only with other contributors.                                                                     |
| Troubleshooting          | Known failure modes exist                              | Symptom, then fix. Keep it to real ones.                                                                                                              |
| License                  | A license file exists                                  | One line linking to it.                                                                                                                               |

## Stack Notes

Hints on what usually matters for the stacks in use. Check the repo rather than assuming.

- **Next.js / Node web app**: Node version from `engines` or `.nvmrc`; package manager from the lockfile (`npm`, `pnpm`, `yarn`, `bun`); env vars from `.env.example`; dev, build and start scripts from `package.json`.
- **Discord bot**: required bot permissions and intents, how to register slash commands, the token as an env var placeholder. "Adding a Command" is the typical Contributing how-to. No server names or invite links.
- **Docker Compose service**: services and exposed ports (table), volumes that hold data (a WARNING if removing them loses data), `docker compose up -d`, how to update and view logs. A repo-level docs skill may override this.
- **Nix config**: hosts or outputs (table), the rebuild command per host (`nixos-rebuild switch --flake .#<host>`, `home-manager switch --flake .#<user>`), how to add a host or module.
- **Python / ML experiments**: Python version and environment tool (`uv`, `poetry`, `pip`, `conda`) from the repo; how to run an experiment and where outputs land; datasets and how to get them; hardware requirements only if the code needs them (e.g. CUDA). No results history; that lives in logs or a results file.
- **Java course project**: JDK version, build tool (Maven or Gradle wrapper), how to build, run and test. Often no Configuration, Deployment or Features sections. With a team, describe the repo's existing conventions.
- **Kotlin Android app**: minimum SDK and JDK, how to build and install a debug APK (`./gradlew installDebug`), any required local config (`local.properties`, API keys as placeholders).

## Style Sample

A short excerpt showing the voice, headings, table, tree and callout in practice.

````markdown
# Quote Bot

Discord bot that saves and replays quotes with slash commands.

## Getting Started

### Prerequisites

- Node.js 20+
- A Discord application with the `applications.commands` scope

### Installation

1. Clone the repo and install dependencies:

   ```bash
   git clone <repo-url>
   cd quote-bot
   npm install
   ```

2. Copy `.env.example` to `.env` and fill in the values below.
3. Register the slash commands:

   ```bash
   npm run deploy-commands
   ```

4. Start the bot:

   ```bash
   npm start
   ```

### Configuration

| Variable        | Required | Description                                      |
| --------------- | -------- | ------------------------------------------------ |
| `DISCORD_TOKEN` | Yes      | Bot token from the Discord developer portal      |
| `CLIENT_ID`     | Yes      | Application ID, used to register commands        |
| `DB_PATH`       | No       | SQLite file path, defaults to `./data/quotes.db` |

> [!WARNING]
> `./data/quotes.db` holds all saved quotes. Back it up before deleting the `data` folder or recreating the container.

## Project Structure

```text
src/
├── commands/   # One file per slash command
├── db.ts       # SQLite access
└── index.ts    # Client setup and command routing
```

## Contributing

### Adding a Command

1. Create `src/commands/<name>.ts` exporting `data` and `execute`.
2. Run `npm run deploy-commands` to register it.
````
