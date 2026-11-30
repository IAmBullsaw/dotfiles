---
name: deep-prompt
description: "Turn a task (issue, MR, bug, TR, design question) into a deeper, task-specific prompt: what a top practitioner would do that was not asked, the rawest material to start from, the concrete methods and tools, and proof that does not rely on the model or the user. Outputs the prompt only; does not do the task. Use when: \"$deep-prompt\", \"deepen this task\", \"deeper version of this\", \"make a deeper prompt for\", \"what would a top professional do here\", \"rewrite my prompt to go deeper\", \"not bigger, deeper\". Not for: doing the task itself (run the produced prompt for that), planning execution order (use plan/planner), scoping unknowns before starting (use scope)."
---

# deep-prompt

A deeper version of the task, not a bigger one. The skill asks four questions about this specific
task and turns the answers into a prompt. The user reviews the prompt and runs it, in this session
or a fresh one.

Why questions and not a checklist: an earlier version froze generic answers ("check concurrency",
"run git blame", "pytest fails before, passes after") into the skill. On a real CI release MR it
produced nothing specific, because the generic answers did not fit. The value is in answering the
questions for the task at hand, every time.

## Procedure

Investigative only. Read-only lookups are allowed and expected; no edits, no posts, no work on the
task itself.

1. **Look at the task's real artifacts**, just enough to answer concretely: open the issue or MR,
   list what exists (files, pipelines, logs, settings), see which tools apply. Without this the
   answers below turn generic.
2. **Answer the four questions**, specific to this task, about 15 lines in total:
   1. **Unasked:** what a top practitioner in this exact field would do here that was not asked.
      Usually the irreversible step, the path that has not run yet, or the comparison against the
      source of truth.
   2. **Rawest material:** what they would start from, and which inputs are already digested
      (descriptions, READMEs, summaries, earlier chat answers). Digested inputs are claims to check.
   3. **Methods and tools:** named concretely: commands, APIs, files, test techniques. No
      "investigate", "analyze" or "review carefully".
   4. **Outside proof:** what, other than the model or the user, shows the result is right. Each
      item is a command with its expected output, or a response from an external system (an API, a
      CI run, a validator). Drop any item that is neither.
3. **Write the prompt** that asks for exactly that:
   - the task restated with its depth, and an explicit "depth, not breadth: no added scope";
   - the raw sources by name, and the digested ones marked as claims to verify;
   - the methods to use;
   - the proof criteria, each with command and expected result;
   - findings split into blocking and follow-up;
   - "post nothing until I approve" when the task has side effects outside the repo.
4. **Output** the four answers, then the prompt in one code block, and stop.

## Output shape

```
1. Unasked: ...
2. Rawest material: ... (digested: ...)
3. Methods and tools: ...
4. Outside proof: ...

<the prompt, in one code block>
```

## Worked example (shortened)

Task: "review the MR that adds a release stage to this repo's CI".

- Unasked: review the path that only runs after merge (tag pipeline, publish, registry trigger),
  not the green merge-request dry run. The first merge publishes an immutable version.
- Rawest material: the resolved pipeline per ref, the downstream registry's CI and uplift script,
  the MR this was ported from, the built archive artifact, project settings via the API. Digested:
  the MR description and README.
- Methods: CI lint API with a dry run against a tag ref, a failure-mode table per tag-only job
  (fails before, during or after its side effect; is a rerun safe), a three-way diff against the
  ported source, a throwaway consumer that builds the module.
- Outside proof: the lint API's job list, the consumer build exiting 0, shellcheck exiting 0, API
  responses showing each prerequisite exists.

The prompt then asks for exactly those, as the reviewer who is on call when the first tag runs.

## Done when

- All four answers name things from this task, not things that would fit any task.
- Every proof item is a command with expected output or an external system's response.
- The prompt is in one code block and nothing in the task has been done.
