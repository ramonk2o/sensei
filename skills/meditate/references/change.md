# A change to a plugin

The plugin exists, and the change is planned here and built by `train`, one issue at a time. The rounds settle every decision `train` would otherwise have to ask the user for before planning (`../../../shared/ready.md`).

## Before the first round

Read:
- the project's CLAUDE.md, for its facts (the documents' language, where the backlog lives), and its `docs/principles.md`;
- the skills the change touches, and every other skill or listing (README, manifests) that states the same rule: search for its key terms;
- the backlog entries about it, including any the change came from. In GitHub issues, find them and read them as `../../../shared/issues.md` says (Check for duplicates; Writing to issues).

When the CLAUDE.md doesn't name sensei, say that `/sensei:prepare` sets the project up for `train`, which builds the issues. While it gives no Backlog fact, they go to `backlog/`.

## What to settle

The case comes first: the rest depends on it.
- **The case,** or the reason that stands in for it: what counts, and when, is in `../../../shared/ready.md`. For a new skill, it is the requests the skill must serve and the good result for each.
- **The behavior wanted:** what each skill involved does after the change, for each request of the case. With only a reason, what each skill involved holds, states or points to after the change and, when answers change, which kind of request gets a different answer and how, without inventing a request; the criteria for it are in `../../../shared/backlog.md`, Acceptance criteria.
- **The border:** what the change leaves out and, when scope moves between skills, which requests fall on each side.
- **Skills:** for a new skill, a scope that moves, or content several skills will share (it goes in the plugin's `shared/` folder), also settle what applies of the Skills group in `new-plugin.md` (What to settle): the split, the folder and borders, the invocation, which `shared/` file holds the content.
- **Principles:** a change that goes against one of the project's principles is a design decision. Name the principle and recommend a way out, weighed as `../../../shared/conflicts.md` says.

## Writing

Write the issues where the CLAUDE.md's Backlog fact says, as `log` does: in the format of `../../../shared/backlog.md`, and through `../../../shared/issues.md` (Writing to issues) when they live in GitHub issues. In issues, say before the OK that they're visible to everyone who can see the repository once created.
- **An entry the change came from** becomes one of the issues, rewritten in place, so it keeps its number and discussion. When no issue matches it, discard it with "split into #…" as the reason.
- **In `backlog/`,** commit only the entry files, on the branch you're on ("Backlog: plan <the change>").

## Next step

Build the first issue with no open blocker with `train` (e.g. "let's build #12"), on its tier's model (`../../../shared/models.md`). To take several to main without stopping, name them to `train` as a batch (e.g. "build #12 to #14 and merge each"). `log` shows what's next.
