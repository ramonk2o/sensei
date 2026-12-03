# Backlog in GitHub issues

When the project's CLAUDE.md gives GitHub issues as its Backlog fact, the backlog lives in the repository's issues instead of `backlog/`. The mapping from an entry to an issue, writing to issues, checking for duplicates and a contributor's issue are in `../../../shared/issues.md`, which every skill that reads issues uses; read it first. This file holds the operations `log` runs on issues.

## Operations

- **Capture:** as in `../../../shared/backlog.md`, then `gh issue create --title "<title>" --body-file <file> --label <area>,<type>,<readiness>`, adding `--blocked-by <numbers>` when it has blockers and the relationship is available. Give the maintainer the link.
- **Change readiness or blockers:** `gh issue edit <number> --add-label <readiness> --remove-label <the other>`; `--add-blocked-by` or `--remove-blocked-by <numbers>`.
- **Check for duplicates:** as `../../../shared/issues.md` says.
- **List:** `gh issue list --state open --limit 200 --json number,title,labels`, grouped by area label, each with its number, type and readiness.
- **What's next:** `gh issue list --state open --limit 200 --json number,title,labels,body,blockedBy,assignees`, then as `../../../shared/backlog.md` says, with each entry's open blockers as it defines them (An entry, Blocked by).
- **Discard:** only on the maintainer's word: `gh issue close <number> --reason "not planned" --comment "<why discarded> (YYYY-MM-DD)"`.
- **Clean up and reorganize:** as in this folder's `backlog.md`, plan first; moving entries between areas is a change of labels.
- **A contributor's issue:** as `../../../shared/issues.md` says.
