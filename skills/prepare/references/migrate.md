# Migrating the backlog to issues

When a project moves its backlog to issues and `backlog/` or a BACKLOG.md has entries (a plan from `meditate`, or an older backlog):
1. List the issues to create, one per entry, with title and labels. Say that they become visible to everyone who can see the repository as soon as they're created. Wait for the OK, which also covers creating the labels they need.
2. Create them in number order, or a BACKLOG.md's order, so a `meditate` plan keeps its build order in the issue numbers. Discarded entries become issues closed as not planned, with their Why discarded as the comment. Once all exist, set each entry's blockers to the new numbers.
3. Once every issue exists, remove `backlog/` or BACKLOG.md, in the commit of the change that moved the backlog. If a creation fails, stop with the files still in place and say which issues exist, so the backlog isn't left in two places.
