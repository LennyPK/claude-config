# Comments

Applies to code and config in any language. Examples use `#`; use the file's own comment syntax.

Default: no comment. Add one only where a reader would otherwise guess wrong. In code you're writing, prefer a clearer name or a smaller function over a comment explaining an unclear one.

In an existing file, follow its comment conventions (casing, placement, docstring style) where they differ from these rules. Consistency within a file matters more than these defaults.

## Write

- Why it's done this way, or what breaks if it's changed
- Constraints that aren't visible: ordering, timing, thread safety, an external system's quirk
- Units and meanings a bare literal doesn't show: `# seconds`, `# MB`, `# 0 = unlimited`
- A pinned or held-back version: what unblocks upgrading
- Anything that looks removable but isn't: say what breaks without it
- A workaround: link the upstream issue or docs when one exists
- Landmarks in long markup (JSX, HTML templates): a short label above an anonymous wrapper like a bare `<div>`, or above a skeleton saying which real element it stands in for. Skip it when the component name already says it

## Don't write

- What the code already says (`# increment counter`)
- History: "was", "used to", "moved from", "instead of". That belongs in the commit message
- Notes about the edit itself: "updated to use X", "fixed bug", "new implementation", "added as requested". They only make sense during the change and mean nothing to the next reader
- Secrets or personal data
- Filler or hedging: "note that", "this is used to", "I think"
- Banner headers, author names or date stamps. Lines a tool or licence requires stay (shebangs, licence headers, `# syntax=` directives, editor modelines)

## Placement

- A comment above a block covers the whole block. This is the default
- Trailing comments only for a single line the block comment doesn't cover. Align them when several sit together

## Voice

- Short fragments: lowercase start, no full stop
- One line where possible, two at most. If a comment runs past the code's line length, wrap it onto the next comment line rather than letting it run on
- A link goes on its own line
- Present tense; makes sense on its own without another file
- Docstrings and public API docs: full sentences, following the language's convention (PEP 257, JSDoc, rustdoc, etc.). Only add them where the repo already uses them or for a public interface; don't docstring every function. Start with a one-line summary; add more only for behaviour a caller would otherwise get wrong

## Specific cases

- Name a magic number instead of commenting it, where the language allows: `TIMEOUT_SECONDS = 30` over `30  # seconds`. The name goes everywhere the value is used. Config files often can't do this, so a comment is the fallback there
- Lint and type suppressions need the specific rule and a reason: `# noqa: E501 (generated URL)`, not a bare `# type: ignore` or `// eslint-disable`

## TODOs

- `TODO: <what and why>`, with a link or issue number when one exists
- Don't leave TODOs for things that can be done in the current change

## Commented-out code

- Not by default; delete it, git has the history
- Allowed when it's off on purpose or for a test, with a fragment above saying which and why: `# off: <reason>` or `# testing: <what>`
- Remove a testing block once the test is done
- Upstream's optional config may stay commented out as shipped

## Maintenance

- When code changes, update or delete the comments that describe it. A wrong comment is worse than none

## Examples

Most comments sit above the line or block they explain. Trailing comments are for a short note on a single line.

Good block comments: each says something the code can't.

```python
# always close the response to free resources
response.close()

# each column = one command
for col in range(4):
```

```js
// reset pagination when filters change
params.delete("page")

// announcement has no region targeting => visible to all
{ targetRegions: { none: {} } },

// sync guild members first, so scores link to real names
await updateMembers(interaction)
```

```tsx
// optional titles for known routes; falls back to humanized segments
const TITLE_MAP: Record<string, string> = {

// types align closely; cast for client types that use string dates already
return assignments as unknown as Assignment[]
```

```yaml
# shortest track upstream publishes — no bare 2026 tag exists
image: ghcr.io/goauthentik/server:2026.5@sha256:5a77d345…
```

Good markup landmarks: they name what the markup doesn't.

```tsx
{/* search input */}
<div className="relative flex-1">

{/* status - read only */}
<div className="grid gap-3">

{/* search input skeleton */}
<Skeleton className="h-10 flex-1" />
```

Good trailing comments:

```yaml
user: root # needs root to use the mounted docker.sock (outpost management)
AUTHENTIK_ERROR_REPORTING__ENABLED: "false" # don't phone home to Sentry
```

```python
if button_state == 0:  # LOW = pressed (pull-up)
```

Good doc comments: full sentences, saying what the function means and anything surprising about it, not how it works line by line.

```js
/** Inclusive number of calendar days from `from` to `to` (0 if `to` is before `from`). */
function daysBetween(from, to) {

/**
 * The Wordle a results post is for: the day before it was posted, stored at 10:00 local time.
 * @param {import("discord.js").Message} message
 */
function getWordleDate(message) {
```

Weak, and what to do instead:

```python
# repeats the next line: drop the comment
# Build the full URL for the passthrough endpoint
url = URL_PREFIX + SERVER_BASE_ADDRESSES[0] + PASSTHROUGH_URL_SUFFIX

# name already says it: drop the comment
DEBOUNCE_DELAY_MS = 1000  # Debounce delay in milliseconds

# out of date, so worse than none: fix or drop it
BACKWARDS = 0b0010  # 0b0001

# bare suppression: name the rule and give a reason
import api_net  # noqa
import api_net  # noqa: F401 (<why it's imported but unused>)
```

```tsx
{/* component name already says it: drop the comment */}
{/* Connected Robots */}
<RobotList connectedRobots={robots} />
```

```js
// repeats the next line: drop the comment
// Get the total number of pages
const totalPages = Math.max(1, Math.ceil((count || 0) / pageSize))
```
