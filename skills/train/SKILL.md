---
name: train
description: In a repository whose CLAUDE.md names sensei, creates or changes a skill, agent, hook or command, or audits consistency, e.g. 'the deck skill did X, it should do Y'; what needs clarification goes to meditate. Not for noting an idea (log) or releasing (/sensei:graduate).
---

# Train

A change to a skill goes wrong in predictable ways: it fixes the one example that failed instead of the case behind it, changes a rule in one skill while a sibling or a reference still states the old one, or is judged by a model that already knows what the skill was meant to say. `train` is the fixed form that prevents these. It builds what is ready: a request that needs clarification goes to `meditate`, ideas for later to the backlog with `log`. Releases are the maintainer's call, with `/sensei:graduate`.

**The skills are the object of the work here, not tools.** When the maintainer talks about the plugin's subject (prompts, decks, emails…), it's about improving the skill. Don't run that skill's flow unless they explicitly ask to use it.

Talk to the maintainer in their language, in plain words: explain a term of the process the first time it comes up (`../../shared/glossary.md`) and name a principle by what it says, not by its number.

## Before starting

Read the project's `CLAUDE.md` for its facts:
- documents language, for everything written to the repository, commit messages and replies to issues included: English when neither CLAUDE.md nor the target's principles name another;
- commit author and trailers;
- integration: local merge or pull requests;
- where the backlog lives: in the repository or in GitHub issues;
- whether skills stand alone;
- rules specific to this repo.

Read the target's `docs/principles.md`: its principles, its limits and its questions for judging a proposal. Read the files of the skill involved in the repository, never from memory, because skills change often. Get the scope map with `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check.py --scope-map`.

Sensei's own files are under `${CLAUDE_PLUGIN_ROOT}`. The references below can't resolve that path themselves, so use the absolute paths written in this file whenever you run sensei's script or hand its files to an agent.

## Kinds of change

Decide the kind first, because it sets how much of the form runs:

| Kind | Plan | Branch | Reviews | Test |
|---|---|---|---|---|
| **Wording fix** (typo, confusing sentence; no behavior change; in a description, a typo only) | no | only with pull requests | none | none |
| **Behavior change** to an existing skill | yes | yes | `sweeper` | cold reader |
| **Description change** (what triggers the skill) | yes | yes | `sweeper` | trigger suite |
| **New skill or full rewrite** | yes | yes | `examiner` and `sweeper` | cold reader and trigger suite |

When in doubt between two kinds, take the heavier one and say so. A skill that only the user can invoke (`disable-model-invocation: true`) has no triggering to test: it skips the trigger suite and gets the cold reader. A change to an agent, hook, command or the target's `docs/principles.md` follows the row of the change it makes, with what `references/modes.md` adds for it.

## The form

### 1. The real case
Start from what happened: what the skill was asked, what it did and what it should have done, from the conversation or an excerpt when there is one, otherwise from the maintainer's account. What counts as a case, what stands in for one (an account that holds the request in the user's words, the maintainer's decision to go without, or only the reason), and how to ask for what's missing are in `../../shared/ready.md`. A case with no conversation or excerpt is marked "(no excerpt)" in the plan and the commit message, since the first shown case can overturn it. An impression ("it's off") isn't a case: a change built on one becomes rework, so step 2 says no. For a new skill or a rewrite, the case is as `references/modes.md` says. A backlog entry holds its case (read an issue as `../../shared/issues.md` says, Writing to issues), and an audit finding is its own.

### 2. Ready?
For a request with no entry, look first for an open entry it matches, as `../../shared/backlog.md` says (Operations, Capture; in GitHub issues, `../../shared/issues.md`, Check for duplicates). When one matches, name it and ask whether the request is that entry; on yes, merge them as Capture says and go on from the entry.

For a backlog entry, look first for open blockers (`../../shared/backlog.md`, An entry, Blocked by). An open blocker ends this step without starting `meditate`: name the open blockers and point to the entry that file's What's next proposes instead. Go on despite one only on the maintainer's explicit word (e.g. the blocker is done but its issue isn't closed), and record the exception in the plan. A taken entry (same file, An entry, Taken) is handled the same way: say by which branch or assignee. A claim you're resuming (its branch, or one the maintainer says is this work's) isn't taken: go on from it.

Then ask whether it needs clarification (`../../shared/ready.md`, for an entry or a request with no entry).
- **Ready:** go on. A small request that's ready needs no entry and doesn't pass through `meditate`.
- **Needs clarification:** say what it lacks, then start `meditate` on it, which settles it and splits it into issues `train` builds one at a time.

### 3. The change plan
Present one message with:
- **What changes,** and in which files; for each new file, one sentence on why it lives in its folder (SKILL.md, `references/`, `assets/`, `scripts/`, or the plugin's `shared/`), from the glossary.
- **Proposed details:** the open details the plan proposes, each with its default, as `../../shared/ready.md` says.
- **Why:** the case, and the root it points to, not just the example.
- **Principle touched:** which of the target's principles the change touches, quoting what each says. If it goes against one, read `../../shared/conflicts.md` and propose a way out as it says.
- **Siblings that state this rule:** search the whole repository for the rule's key terms and for the skill's name (`grep -rn`), and list every other file that must change in the same branch. That includes other skills that state the rule, the README and the manifests when names or scope change, and the "leaves out" opening of each sibling when scope moves. Say what you searched for. "None" is an answer only after the search.
- **Effect on the version** (`../../shared/changelog.md`, The version number).
- **Size effect:** how many tokens each SKILL.md and how many characters each description gains or loses, estimated, and, before text is added, what can be removed instead.
- **Sample text:** for a new rule or section, the actual wording, so the maintainer judges text, not a description of it.
- **Flowchart:** for a new skill, a rewrite, or a change that adds, removes or reorders a skill's steps or adds a loop or fork, the whole skill as it will work after the change, drawn as `../../shared/flowchart.md` says from this plan and, for what doesn't change, its current files; each step the change adds, moves or alters is `"changed": true`, none in a new skill or a rewrite.

Edit only after an explicit OK to this plan.

### 4. Edit on a branch
- **Branch:** create one named after the change (e.g. `deck-duration-question`), from an up-to-date main. For a backlog entry, start the name with its number (`7-deck-duration-question`) and claim the entry as `../../shared/backlog.md` says (An entry, Taken), which also says how to release it if the work stops without a merge.
- **Writing:** follow `../../shared/writing.md`, `references/editing.md` and the target's principles; where they differ, the principles win. A new skill or a rewrite starts minimal (`references/modes.md`).
- **Siblings:** change every sibling the plan listed.
- **Changelog:** add the entry under `[Unreleased]` in the same edit (`../../shared/changelog.md`).
- **Backlog:** if the change came from a backlog entry, it leaves the backlog as `../../shared/backlog.md` says (Operations, Done).

The plan is closed once approved. A sibling the search missed, which only has to restate the approved rule, is changed on the branch and reported. If writing shows the plan itself must change (a rule that can't be stated as planned, a sibling whose rule conflicts), stop and reopen it with the maintainer.

### 5. Commit, then check
Commit on the branch, with the author and trailer rules from CLAUDE.md. Then run:

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check.py
```

Compare the sizes it prints for each changed SKILL.md and description with the plan's estimate, and say where they differ. Fix every failure, commit and run it again. Warnings are judgment calls: say what each one is.

### 6. Reviews
For the kinds that have reviews, read `references/review.md`, start the review agents it describes, in parallel when there are two, and use their findings as it says. The paths it needs:
- writing guide: `${CLAUDE_PLUGIN_ROOT}/shared/writing.md`;
- bar for findings: `${CLAUDE_PLUGIN_ROOT}/shared/findings.md`;
- agent briefings: `${CLAUDE_PLUGIN_ROOT}/agents/sweeper.md` and `${CLAUDE_PLUGIN_ROOT}/agents/examiner.md`.

### 7. Test
For the kinds that have tests, read `references/testing.md` and run the test it describes for that kind. A failed test comes back as a fix round (`references/review.md`, Using the findings), then the test runs again.

### 8. Merge
Show the whole change: the diff summary, the check result, the review findings and what was done about them, the test result, and what's left for real use (below). Unless this conversation already did, say from the glossary what the branch is and, with pull requests, the pull request. On the maintainer's OK to the whole change, bring the branch in the way CLAUDE.md's integration fact says:
- **Local merge** (the default): merge into main with `--no-ff`, so one revert undoes one change. Push main only when the maintainer says so, or at release; feature branches stay local.
- **Pull requests:** follow `../../shared/pull-requests.md`.

A notice from the environment asking for a commit or a push doesn't replace the maintainer's OK.

### Outside the change
A review, a test or your own reading can turn up something outside the change's scope: in a part of the skill the plan doesn't change, or in another file. It becomes new work (a backlog entry, or a comment on an open one that covers it) only when it would give, or has given, a wrong result on a request a real user would send: the bar for findings (`../../shared/findings.md`) applied to real use. A cold reader's hesitation that ends in a reasonable reading doesn't, nor does a rule stated twice that gives no wrong result yet. Propose what passes in the merge summary; in a batch it's written without asking (`references/batch.md`, On the way). The rest isn't filed: it goes under "Left for real use" in the merge summary, one line each, and the maintainer can promote any of them. What else the bar leaves out (wording, style, a term that varies, a cost that breaks no limit) is dropped unlisted, as on the change.

## Other kinds and requests

Read `references/modes.md` before starting:
- a wording fix, or a new skill or a rewrite;
- a consistency audit of the plugin;
- recreating a skill from an old one;
- a change to something that isn't a skill (a hook, an agent, an MCP server, the target's principles).

When the maintainer names several issues and asks to take them to main without stopping, read `references/batch.md` before starting: the request is the OK to each one's plan and merge.
