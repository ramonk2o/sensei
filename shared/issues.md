# Backlog in GitHub issues

When the project's CLAUDE.md gives GitHub issues as its Backlog fact, the backlog lives in the repository's issues instead of `backlog/`. It shows what's wanted as it changes, without waiting for a merge, and a contributor's report is already in it. CHANGELOG.md stays a file, since it changes in the same commit as the skills.

Everything in `backlog.md` and `ready.md` (this folder) still holds (each entry starts from its case, what each field is for, when an entry is ready, write only what the maintainer said) except where entries are stored, which this file replaces. Use `gh`, signed in (`gh auth status`). If it isn't, or the repository has issues turned off, stop and tell the maintainer: falling back to `backlog/` would split the backlog in two places. This file holds what every skill that reads or writes issues uses; the operations only `log` runs on them are in `../skills/log/references/issues.md`.

## Mapping

| `backlog/` | Issues |
|---|---|
| An entry's file and its number | An open issue and its number |
| `title` | The issue's title |
| The body | The issue's body |
| `labels`: the area and the readiness | The same labels: the skill's folder name or `plugin`, and `ready` or `needs-clarification` |
| `type` | A label: `idea`, `bug` or `debt` |
| Blocked by | GitHub's blocked-by relationship, in place of the body's field, when `gh issue list --limit 1 --json blockedBy` succeeds; otherwise, or when a blocked-by command fails, the field |
| Taken: a branch named `<number>-…` | An assignee: `gh issue edit <number> --add-assignee @me` claims it, `--remove-assignee @me` releases it |
| `status: discarded` | Closed as not planned, with a comment giving the reason and the date |
| Done: the file is removed | `Closes #<number>` in the pull request's body, or in the merge commit's message with local merge, so the issue closes when the change reaches the default branch |

A label that doesn't exist yet (`gh label list`) is created on first use (`gh label create <name>`).

## Writing to issues

Everyone who can see the repository sees an issue as soon as it's written, so it asks for the same OKs as `backlog/` does: an entry the maintainer dictated is the OK to create its issue, and a capture that interprets the conversation shows the draft first. Changing the body of an issue someone else opened shows the change and waits for the OK, since it rewrites their text.

Read an issue again before using it (`gh issue view <number> --comments`): others comment on it. When a newer comment changes what the body says (a decision, the scope), ask the maintainer which holds, then update the body so it stays the entry.

Write issues and comments in the documents' language (the CLAUDE.md's, English when it names none), as `backlog/` is.

Nothing about the backlog is committed in this mode: the issue is the record.

- **Create:** `gh issue create --title "<title>" --body-file <file> --label <area>,<type>,<readiness>`, adding `--blocked-by <numbers>` when it has blockers and the relationship is available. Give the maintainer the link.
- **Change readiness or blockers:** `gh issue edit <number> --add-label <readiness> --remove-label <the other>`; `--add-blocked-by` or `--remove-blocked-by <numbers>`.

## Check for duplicates

`gh issue list --state all --search "<key words>"`. Capture's search for a similar entry (`backlog.md`) covers closed issues too, and a closed issue is done or discarded (closed as not planned, with the reason in a comment):
- **Open:** show it and ask whether to merge, as Capture says.
- **Discarded:** show it with its reason and ask whether it comes back. On yes, reopen it (`gh issue reopen <number>`) and merge the new account into its body as Capture says; on no, nothing is written.
- **Done:** the change already exists (when it covers only part of the idea, treat the rest as a new case, below). Link the issue and the pull request or commit that closed it (`gh issue view <number> --comments`), say so, and write nothing. If the maintainer says it still happens or is wanted differently, that is a new case: write a new issue whose Motivation names the done one (`#<number>`) and what it left out.

## A contributor's issue

Once the maintainer accepts it as an entry, add its area, type and readiness labels. It isn't copied anywhere: the issue is the entry. When it lacks the case, or the reason that stands in for it (`ready.md`), ask for it in a comment, on the maintainer's OK to the text.
