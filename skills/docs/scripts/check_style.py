#!/usr/bin/env python3
"""Flag mechanical house-style issues in Markdown docs.

Usage: check_style.py FILE.md [FILE.md ...]

Checks prose outside code blocks for pronouns, emoji, dates, likely
hard-wrapped lines, non-Title-Case headings, and GitHub alert usage; checks
code blocks for shell prompts. Output is hints, not verdicts: quoted text, UI labels and
proper nouns can trigger false positives. Exits 1 if anything was flagged.
"""

import re
import sys

PRONOUNS = re.compile(r"\b(you|your|yours|yourself|we|our|ours|us|I|me|my)\b(?!/)", re.IGNORECASE)
DATES = re.compile(r"\b(last (updated|modified|reviewed)|as of)\b|\b(19|20)\d{2}-\d{2}-\d{2}\b|\b\d{1,2}[/-]\d{1,2}[/-](19|20)\d{2}\b|\b(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]* (19|20)\d{2}\b", re.IGNORECASE)
EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U00002B50\U00002705\U0000274C]"
)
PROMPT = re.compile(r"^\s*(\$|>|PS>|C:\\>)\s+\S")
ALERT = re.compile(r"^\s*>\s*\[!(\w+)\]")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
INLINE_CODE = re.compile(r"`[^`]*`")
LINK_URL = re.compile(r"\]\([^)]*\)")
SMALL_WORDS = {
    "a", "an", "and", "as", "at", "but", "by", "for", "in", "nor", "of",
    "on", "or", "per", "so", "the", "to", "up", "via", "vs", "with", "yet",
}
SHELL_LANGS = {"", "bash", "sh", "shell", "zsh", "console", "powershell", "ps1", "fish"}
MAX_CALLOUTS = 2


def strip_inline(text):
    return LINK_URL.sub("]", INLINE_CODE.sub("", text))


def heading_issue(text):
    words = strip_inline(text).split()
    for i, word in enumerate(words):
        core = word.strip("()[]:,.!?\"'")
        if not core or not core[0].isalpha():
            continue
        if i > 0 and core.lower() in SMALL_WORDS:
            continue
        if "/" in core or "." in core or any(c.isupper() for c in core[1:]):
            continue  # code or brand name with its own case
        if core[0].islower():
            return f'"{core}" should probably be capitalised'
    return None


def is_list_or_table(line):
    s = line.lstrip()
    return bool(re.match(r"([-*+]|\d+\.)\s", s)) or s.startswith("|")


def check(path):
    issues = []
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    in_code = False
    code_lang = ""
    open_fence = ""
    in_front_matter = bool(lines) and lines[0].strip() == "---"
    callouts = 0

    for n, line in enumerate(lines, 1):
        if in_front_matter:
            if n > 1 and line.strip() == "---":
                in_front_matter = False
            continue

        fence = re.match(r"^\s*(`{3,}|~{3,})\s*(\S*)", line)
        if fence:
            marks = fence.group(1)
            if not in_code:
                in_code, code_lang, open_fence = True, fence.group(2).lower(), marks
                continue
            # only a bare fence of the same kind and at least the same length closes the block
            if marks[0] == open_fence[0] and len(marks) >= len(open_fence) and not fence.group(2):
                in_code = False
                continue

        if in_code:
            if code_lang in SHELL_LANGS and PROMPT.match(line):
                issues.append((n, "shell prompt in command block; drop it so the line is copy-pasteable"))
            continue

        alert = ALERT.match(line)
        if alert:
            callouts += 1
            kind = alert.group(1).upper()
            if kind not in ("WARNING", "IMPORTANT"):
                issues.append((n, f"[!{kind}] callout; only WARNING and IMPORTANT are used"))

        prose = strip_inline(line)

        heading = HEADING.match(line)
        if heading:
            problem = heading_issue(heading.group(2))
            if problem:
                issues.append((n, f"heading not Title Case: {problem}"))

        for m in PRONOUNS.finditer(prose):
            word = m.group(0)
            if word == "I" or word.lower() != "i":
                issues.append((n, f'pronoun "{word}"'))

        if EMOJI.search(line):
            issues.append((n, "emoji"))

        if DATES.search(prose):
            issues.append((n, "date in docs; leave dates to git history"))

        # Likely hard wrap: a plain prose line followed by another plain prose line.
        nxt = lines[n] if n < len(lines) else ""
        if (
            prose.strip()
            and nxt.strip()
            and not heading
            and not is_list_or_table(line)
            and not HEADING.match(nxt)
            and not is_list_or_table(nxt)
            and not line.lstrip().startswith(">")
            and not re.match(r"^\s*(`{3,}|~{3,}|<)", nxt)
            and not nxt.startswith("  ")
        ):
            issues.append((n, "possible hard wrap; keep each paragraph on one line"))

    if callouts > MAX_CALLOUTS:
        issues.append((0, f"{callouts} callouts; at most {MAX_CALLOUTS} per README"))

    return issues


def main(argv):
    if len(argv) < 2:
        print(__doc__.strip())
        return 2
    flagged = False
    for path in argv[1:]:
        for n, msg in check(path):
            flagged = True
            where = f"{path}:{n}" if n else path
            print(f"{where}: {msg}")
    if not flagged:
        print("No style issues flagged.")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
