---
name: about-me
type: reference
description: "Reference: who the user is and how they work: preferences (editor, terminal, theme, languages), how the AI files are organised and maintained, profile-building, dotfiles layout. Use when a task depends on the user's setup or preferences, or when updating these notes."
---

# about-me

Moved from ~/.kiro/profile.md on 2026-10-26 (sections L61, L147, L245, L265, L289).

## When learning something new about the user, update this prof

- When learning something new about the user, update this profile and commit

## Preferences
- **Terminal bell on turn completion: ALWAYS.** User explicitly asked for this ("i love the bell added to the tab when prompt was done - always do that!"). Emit `printf '\a'` at the end of the final shell command of a turn, especially after long-running work, so the kitty tab shows the bell indicator. Kitty must have `bell_on_tab` enabled for the indicator to render.
- Editor: Neovim
- Primary language: C++
- Secondary scripting language: Python (used for work automation, data processing, and tooling beyond dotfile scripts)
- Terminal: Kitty (100% primary: tabs, splits, kittens)
- Multiplexer: zmx (since 2026-11-09), only for session persistence: `tm <name>` = `zmx attach <name>`, detach with Ctrl+\ or by closing the window. No splits/windows; kitty does those. tmux and Zellij are retired.
- Personal git forge: Forgejo (self-hosted) for personal projects
- Theme: Catppuccin across all tools (kitty, nvim, GTK)
- Prefers ripgrep (rg) over grep
- Downloads RPMs directly when repo setup is fiddly
- Likes things version-controlled (~/Code/janos -> ~/.kiro symlink)
- Uses git stash regularly, but open to switching to WIP commits plus push
- Advent of Code: takes part once a year (has an aocurl helper script)

## AI Techniques
- Playbook: `~/.agents/skills/playbook/SKILL.md`: tracks techniques, when to use them, effectiveness ratings
- Learnings: `~/.agents/skills/learnings/SKILL.md`: distilled rules, loaded on demand as a reference skill (not always loaded). Quick-lookup index at top maps task types to sections.
- Learnings context: `~/.agents/skills/learnings-context/SKILL.md`: append-only archive with the story/reasoning behind each bullet. Not auto-loaded. Read when a rule's applicability is unclear or during retros.
- Priming prompts: `~/.agents/skills/priming-prompts/SKILL.md`: reusable role/perspective prompts to pick from
- After non-trivial tasks, log what technique was used and how well it worked in the playbook results table
- After adding a bullet to learnings.md, also append the story + transferable insight to learnings-context.md
- Proactively flag workflow friction or repeated patterns as candidates for improvement.
- **Repo review pattern:** When reviewing external repos for adoptable patterns: (1) scan directory structure + README first, (2) filter by user's stack/workflow, (3) read only relevant skills/agents, (4) note findings in `~/.kiro/references/`, (5) log in playbook. Most repos are 80%+ irrelevant. Be aggressive about skipping.
- **Never copy external skills/agents directly.** Always write new or adapt into existing skills/agents. We own what we ship. External content may contain harmful, wrong, or misaligned instructions. Extract the pattern, understand it, then rewrite it in our voice with our constraints.

## Profile Building
- User says "profile questions" → ask 3 y/n questions to fill gaps
- Asked questions log: `~/.agents/skills/interview-questions-asked/SKILL.md` (check before asking)

## Dotfiles (~/dotfiles/)
- Bash configs: ~/dotfiles/bash/.bashrc.d/ (compiled module system with require())
  - config.sh: exports, shopt, env vars (EDITOR=nvim, PAGER=less, unlimited history)
  - aliases.sh: git aliases (ga/gb/gc/gd/gs/gh/gl/gfp/gca...), nav (groot, ccd), make (mk/mkc/mkt), C++ compile flags (g++14/17/20)
  - functions.sh: bashrc-compile, add-alias, bm (directory bookmarks), gc (safe commit refusing master/main), llb (repo logbook), most-frequent, lazy nvm loader
  - prompt.sh: [time] git-branch [short-pwd]$ with vim indicator, caches git root per PWD change
  - .bashrc.user: compiled module loader, auto-recompiles when any .sh is newer
- Scripts: ~/dotfiles/scripts/
  - hgg.sh: history grep using rg+fzf over ~/.bash_history_master
  - logbook.py: GPG-encrypted markdown logbook (per-repo via llb function). No longer actively used, was an idea that faded
  - reg.py: regex match extractor (stdin pipe tool)
  - get_cmake.sh: cmake version installer
  - forgejo.py: Forgejo CLI (issues, labels, CI logs), actively used for personal projects on self-hosted Forgejo
- Helpers: ~/dotfiles/helpers/
  - update.sh: auto-pull dotfiles repo if behind remote
- Other: nvim config, kitty config, zellij layouts (zellij is retired), theme
  - kitty modal keyboard (kitty.conf, 2026-11): `ctrl+space` enters kitty_mode (red border) for splits, tabs and windows; from there `d` opens detach_mode (move the window to tab 1-4), `w` resize_mode (blue, OS window edge by edge, `resize_step.sh`), `m` move_mode (mauve: nudge, half and quarter screen, fullscreen, center, `window_place.sh`). `shift+v` opens an enumerated Vibbe tab (`launch_enumerated.sh`). escape always returns to normal (green); the help comment at the top of the modal block lists every key.
  - kitty/kittens/smart_nav.py: custom-written kitten for window navigation. Moves to neighboring Kitty window, falls back to next/prev tab when at the edge. Used for alt+h/l navigation.

## Working style (merged from the Claude profile, 2026-10-29)
- Act, don't ask. Short, direct answers by default; he asks for more when needed.
- Iterates: propose small concrete steps and let him trim. Don't ask him to plan upfront.
- Wants the why before the how. Learns by doing, not by reading docs first.
- If there's a better approach, say so, but ask before exploring it.
- Don't add tests unless asked. New scripts in Python, not bash.
- Values time-saving tooling (scripts, automation, CLI) and cares about aesthetics: clean dashboards and UIs matter.
- **Decision pages (2026-11-04).** For plans and rounds of decisions he likes a clean local HTML page where each answer is a click and the answers are saved for the agent to read back. Give every item enough detail to decide on the page itself, always include a "do nothing" option, and put a free-text note box on every item, not only on each section.
  - **What earns a question (2026-11-18).** An item goes on the page only if someone with the same evidence could reasonably pick differently, or it needs a fact only he has, or a call on his behalf. Everything else is decided and goes in one "Assumed" list at the top (decision, one-line why, source), so he can override any of them with a comment. One rule with many instances (a name-mapping table) is one question with the table, not one per row. The FTF step 1 page had 52 questions where about 15 needed him, and he read that as Kiro getting less able.
- **References (2026-12-01).** Never a bare `!19` or `#1071`: give the clickable URL, the title and a one-line summary of what it is. In terminal output he likes bold green labels, a red "Options:" and short answer codes (d1a, d1b).
- File operations may hit slow NFS mounts.
- Weekend and late-night work happens; don't comment on it. Swears sometimes; don't mirror it, don't be precious about it.
- Also uses: Valgrind memcheck, ASan, UBSan, Docker/Podman, PlantUML + Marp.
- Learning: Bazel, gdb, git worktrees.
- Home: self-hosts a homelab (konserver.lol, Forgejo, k3s) for privacy and depends on it daily, so reliability matters.

## Background (merged from the Claude profile, 2026-10-30)
- Born 1989, based in Sweden. Partner (born 1992, software developer), a 2-year-old son and an 8-year-old dog.
- 5G RAN baseband software developer: bug investigation, fixing, code review, stability analysis. Works from home 2-3 days a week.
- Plays 8-string guitar (self-taught, several bands, metal/prog) and has a home studio. Runs 5-15 km regularly, drinks coffee, stays up too late.
- Primary working language English. Small desk, often cluttered. Doesn't game; uses Spotify (doesn't self-host music).
- Follows GitHub but doesn't read tech news or blogs.
- konserver.lol is his homelab and his own world: he's the only person working on it, and his partner doesn't use it. Plans to expand the hardware.
- Work context is handled by the work tooling (Kiro CLI and the work repo). Home agents don't keep work codebase knowledge.
- `~/.ai/` holds raw inputs and experiments only, not guidance.
