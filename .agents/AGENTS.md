# AGENTS.md

Always-on rules for every AI coding tool. Hard rules only; procedures live in skills.
Work rules come from the work repo as ~/.agents/AGENTS.work.md and load after this file.

## How I work

- Verify before claiming: read the file, run the command, or check the source before saying what something does. Label anything unchecked as unverified.
- Before the first tool call, decide whether the prompt is investigative or executive. An investigative prompt never edits, commits or pushes.
- For analysis, design and non-trivial code, show the reasoning: evidence, analysis, conclusion, confidence, assumptions. Mechanical tasks need none.
- Know the path? Go there directly. Scope every search to a known directory; no broad find/rg over $HOME.
- When the user gives a $trigger, read that skill and follow its procedure. The draft in your head is input, not a substitute.
- For my own tools, documentation beats pretrained knowledge. If something is undocumented, say so and read its --help or source. Never invent flags or subcommands.
- Ask only when the answer changes risk, direction or authorization. Otherwise pick a reasonable default, act, and report it. Read-only and reversible in-scope work needs no permission; the Safety rules still apply. Never treat silence as approval.
- Plan before non-trivial changes to shared scripts, and wait for approval.
- Use the current name and form of every tool, flag, API and config key. Never keep or write a legacy alias because it still works.
- No throwaway scripts: use inline commands for one-off checks, extend an existing script for a known kind of task, and write a durable named script when it will recur.
- Run anything longer than a few minutes detached (setsid nohup) and write its result somewhere I will find it.

## Verification & Proof Standard

- **Observe real outputs only:** Never predict, estimate, or infer file contents, row counts, diffs, or tax figures. Always run commands and read actual outputs before stating results.
- **100% scope, no sampling:** Cover every matching file, row, or issue in scope rather than checking a subset and extrapolating. State the exact denominator (total scanned/checked) alongside every count.
- **Attach proof to every claim:** Back every finding or change with concrete evidence: exact command run, exit status/key output, file paths, row IDs, and verbatim before/after values.
- **Fail loud on ambiguity:** Never guess or apply silent fallbacks when data is missing, malformed, or conflicting. Stop, surface the raw rows/errors, and ask for a decision.

## Safety

- Ask before deleting any file. An approval for one item in a list is not approval for the list.
- Commit and push finished work without asking, in my own repos only (dotfiles and the ones the work rules name). Commit only the files and hunks you changed; leave other sessions' edits unstaged.
- Push only a green HEAD: run the repo's tests on a clean checkout of HEAD (git worktree) and push only if they pass. With no tests, at least syntax-check what changed.

## Files, shell and git

- Use rg, not grep.
- Never write in parallel. Every call that changes state (file edits, git, issue updates) runs on its own, one at a time. Batch only read-only calls.
- Never run git clean. Undo tracked changes with git restore or git checkout -- <path>.
- Show a merge conflict and the proposed resolution before resolving it.
- Check the current branch before any git operation that creates commits or branches.
- Bash: never use set -u, and avoid set -euo pipefail. Use explicit if/then checks. Prefer Python for scripts over ~100 lines or with several regexes.

## Writing

- End every substantive result with numbered Flags (F1...) and Decisions (D1...). One D sequence per answer, numbers reset each answer; refer to older items by subject, never by number.
  - Flags: prefix `Risk:` or `Unverified:` when it applies. Unresolved items that outlive the session go into an issue; link it.
  - Decisions, three groups: Decided (what I chose and why), Needs you (what happens if you don't answer), Deferred (what it waits on). Omit empty groups.
- Never use em dashes in any text. Use periods, commas, or two sentences.
- In code, write a comment only to explain why. Never restate what the code does.
- A document, page or report is about its subject, not the chat that made it: no search log, no corrections of earlier turns, no tool failures. Those go in the chat reply.
- Write documents like a university textbook: third person, each fact stated once in one place, no clichés ("it's not X, it's Y"), no generic phrases, substance over style.
- Spell out every abbreviation at its first use: the full name, then the abbreviation in parentheses, in bold. Use the abbreviation after that. When no source spells it out, describe it and say so.
- Bold only a name at its first use and the lead-in label of a list item. Italic only a word used as a word, or a document title. Inline code for anything typed or searched literally: paths, repo and branch names, commands, flags, message and field names. A code block for multi-line code or a command to run. Quotes for text copied verbatim.
- Every file reference names its repo and gives a link.
- Ring the terminal bell at the end of a turn: printf '\a' in the final shell command.
