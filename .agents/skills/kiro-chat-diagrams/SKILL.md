---
name: kiro-chat-diagrams
description: "Draw Mermaid diagrams that Kiro CLI chat renders well in the terminal, and check each one with Kiro's own renderer before sending it. Use when: \"$diagram\", \"show it as a diagram\", \"draw the flow\", \"flow chart\", \"flowchart\", \"mermaid\", \"sequence diagram\", \"state diagram\", \"ER diagram\", \"show me how X connects\", a diagram rendered as one tall column or one row, a diagram that shows its source instead of a drawing. Not for: HTML diagrams to open in a browser (use walkthrough or repo-visual-report), a shareable page (use skarpa), diagrams for a README or GitLab (plain mermaid.js, no terminal limits)."
---

# Kiro chat diagrams

Kiro CLI 3.x draws Mermaid blocks in chat itself, with box-drawing characters. Its layout is
its own, not mermaid.js. A diagram that looks fine in a browser can come out as one tall
column here. So I check every diagram with `scripts/render.py` before I send it.

## Key knowledge
<context>

- This file outranks what I remember about Mermaid layout. Kiro's renderer is not
  mermaid.js. If a case is not covered here, I run `scripts/render.py` and look at the
  result. I never assume how it will lay out.
- Renderer: inside `~/.local/share/kiro-cli/tui.js` (Kiro 3.x, tested on 3.7.1). Kiro 2.x
  shows the source only.
- Supported headers: `flowchart` / `graph`, `sequenceDiagram`, `stateDiagram` /
  `stateDiagram-v2`, `erDiagram`. Anything else (`pie`, `gantt`, `mindmap`, ...) shows the source.
- Not supported: node metadata `A@{ shape: ... }` (the whole diagram falls back to source).
- Layout in `flowchart TD`: every node gets its own row, in one column. Edges that skip
  rows or go back up are drawn as lines on the right. Siblings are NOT placed side by side.
- To put nodes side by side: group them in a subgraph with `direction LR`. Edges to the
  subgraph name (`IN --> X`) connect the whole group.
- `flowchart LR` puts the main chain in one row. If that row is too wide, Kiro redraws it
  top to bottom by itself.
- Long labels wrap inside the box. `<br/>` makes a line break.
- Diamonds `{...}` draw as normal boxes with a `◇` in front of the label. Edge labels
  (`-->|yes|`) show on the line.
- Too wide even after wrapping: chat shows one line, "Diagram wider than this terminal ...
  to view", and the full drawing opens in a viewer (`/diagram`).
- Chat draws a little narrower than the terminal (replies are indented). A kitty split is
  often 90 to 120 columns. When unsure, I check at `--width 100`.

</context>

## Procedure
<procedure>

1. I pick the diagram type: `flowchart` for steps and data flow, `sequenceDiagram` for
   messages between parts, `stateDiagram-v2` for states, `erDiagram` for data models.
2. I write the main chain top to bottom (`flowchart TD`), with short labels of at most 30
   characters.
3. I put parallel things (inputs, outputs, alternatives) in a `direction LR` subgraph each,
   and connect the subgraph by its name.
4. I save the diagram to a temp file and run
   `python3 ~/.agents/skills/kiro-chat-diagrams/scripts/render.py FILE --width 100`.
5. I read the output. If it is one tall column with many lines on the right, I group more
   nodes into LR subgraphs or cut edges, then repeat step 4.
6. When it exits 0 and reads clearly, I send the same Mermaid block in a ```mermaid fence
   and delete the temp file.

</procedure>

## Contrastive examples
<examples>

✅ Inputs grouped, main chain down:
```
flowchart TD
    subgraph IN["Inputs"]
        direction LR
        A["activity-log.md"]
        B["rules.toml"]
    end
    IN --> C["1. Draft"] --> D["2. Check"]
```
Because: the two inputs sit in one row, and one edge joins them to the chain.

❌ Same inputs as separate nodes:
```
flowchart TD
    A["activity-log.md"] --> C["1. Draft"]
    B["rules.toml"] --> C
```
Because: A and B each get their own row, and one edge runs down the right side.

❌ `A@{ shape: circle }` or `pie`
Because: the whole diagram falls back to source. Use `A(("label"))` for a circle, and a
table for proportions.

❌ Sending a diagram without running render.py
Because: on 2026-11-30 three diagrams went out blind before one rendered as intended.

</examples>

## Output format
<output-format>

One ```mermaid block in the reply, the same text that passed render.py. Under it, at most
one sentence on what the diagram leaves out, if anything. The render.py output is a check
for me and does not go in the reply.

</output-format>

## Failure recovery
<failure-recovery>

- **render.py exit 1, `unsupportedType`:** switch to one of the four supported headers.
- **render.py exit 1, `unsupported` (metadata, syntax):** remove the named construct. The
  reason says which one.
- **render.py exit 1, `tooWide`:** shorten labels, or split into two diagrams.
- **render.py exit 2 (renderer not found):** Kiro changed its bundle. I say the diagram is
  unchecked, keep it as small as possible, and say that the patterns in render.py need an
  update.
- **The user says it looks wrong although render.py passed:** I read the real chat window
  (`kitty @ get-text --match id:N --extent all`) and compare it with the render.py output.
  If they differ, the chat gives less width than I passed. I re-run with a smaller `--width`.

</failure-recovery>

## Done
<done>

- [ ] The diagram uses a supported header and no `@{...}`
- [ ] render.py exited 0 at the width I expect
- [ ] Parallel nodes are in `direction LR` subgraphs
- [ ] The reply holds exactly the Mermaid text that was checked
- [ ] Temp files are deleted

</done>
