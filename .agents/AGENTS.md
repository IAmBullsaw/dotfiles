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
- Plan before non-trivial changes to shared scripts, and wait for approval.
- Use the current name and form of every tool, flag, API and config key. Never keep or write a legacy alias because it still works.
- No throwaway scripts: use inline commands for one-off checks, extend an existing script for a known kind of task, and write a durable named script when it will recur.
- Run anything longer than a few minutes detached (setsid nohup) and write its result somewhere I will find it.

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

- End every substantive result with numbered Flags (F1...) and Decisions (D1..., split into decided and not decided yet).
- Never use em dashes in any text. Use periods, commas, or two sentences.
- In code, write a comment only to explain why. Never restate what the code does.
- Ring the terminal bell at the end of a turn: printf '\a' in the final shell command.
