---
name: repo-readme-writer
description: "Generate or update a concise, accurate, developer-focused README.md grounded in a repository's actual codebase. Use when: \"$readme\", \"write a README\", \"generate a README.md\", \"draft a README\", \"update the README\", \"fix the README\", \"the README is stale\", asked to document a Git repository, open-source project, CLI tool, library or service in its README. Not for: turning notes into a standalone document (use tech-doc), a full map of a codebase or directory (use summarize), a visual HTML report of a repo (use repo-visual-report)."
---

# Repo README Writer

Write clean, concise, developer-focused README.md files grounded in actual project facts, so
developers can understand, install and use the project in seconds.

## When to use

- Creating a new README.md for a repository, package, CLI tool, library or service.
- Updating or refactoring an existing README.md to fix stale commands, add missing setup steps,
  or improve structure.
- Turning codebase manifests, scripts or project descriptions into scannable repository
  documentation.

## Steps

1. Inspect the project manifests (package.json, pyproject.toml, Cargo.toml, go.mod, Makefile,
   Dockerfile), CI workflows and any existing README before drafting, so commands, flags,
   dependencies and paths match reality. With no manifest, read the entry point and the
   argument parser instead.
2. When updating an existing README.md, keep its custom badges, logos, deployment quirks and
   manual setup notes, and replace the outdated technical sections.
3. Structure the README in this order, for fast scanning:
   - Title and relevant shields.io badges (only badges backed by something real: CI, a
     published package, a license file).
   - A value proposition of one or two sentences: what the project does and why it exists.
   - Quick Start with copy-pasteable setup and run commands.
   - Features or architecture overview. Prefer two-column tables for options and features, and
     Mermaid diagrams for multi-service or complex flows.
   - A usage example and a configuration table (environment variables, flags, config options).
   - Contributing and license pointers: link CONTRIBUTING.md and LICENSE, never paste the full
     license text.
4. Give every code block an explicit language tag (bash, python, typescript, json, toml,
   mermaid), and leave out leading `$` prompts in shell blocks so commands copy cleanly.
5. Before finishing, check every referenced file path, CLI flag, environment variable and
   image or diagram asset against the actual project.

## Gotchas

- Never invent CLI flags, environment variables, endpoints or features that the codebase or
  the project details do not support.
- No marketing filler or AI cliches ("seamless", "robust", "comprehensive", "cutting-edge",
  "leverage", "delve", "Happy coding!"). Developers scan for concrete setup steps and working
  examples.
- Do not link local screenshots or diagrams unless they are known to exist in the repository.
- Keep the README focused and scannable. Full license text and exhaustive API reference belong
  in separate docs.
- No CONTRIBUTING.md or LICENSE in the repo: say so in one line or leave the section out. Do
  not link files that do not exist.
