# A batch of issues

When the maintainer names backlog issues, as a list or a range, and asks to take them to main without stopping (e.g. "build #210 to #212, open the pull requests and merge them, don't show me the plans"), `train` builds them as a batch. Only the issues named are in it: "all the ready ones" names none, so ask which. The request is the OK to each named issue's plan and merge, and to the steps that leave the machine for it (`../../../shared/pull-requests.md`). It covers no other issue, and every other part of the form still runs.

## Before the first

Read every named issue again (`../../../shared/issues.md`, Writing to issues; in `backlog/`, its file) and sort them:
- **Done:** closed, or its file gone. Skip it: a repeated request doesn't redo it.
- **Left out:** it needs clarification (`../../../shared/ready.md`), or it has an open blocker that isn't in the batch, or it's taken by other work (`../../../shared/backlog.md`, An entry, Taken). Skip it and say why in the report.
- **To build:** the rest, in blocked-by order (an issue after the ones in the batch that block it), and otherwise lowest number first. An issue with a branch `<number>-…` or assigned to the maintainer's own account is resumed from that branch, not left out as taken, since the maintainer named it: the subagent reads what the branch already holds and goes on from the step it reached.

## Each issue

One at a time, in that order. Start a subagent on the issue's model (its Model tier in `../../../shared/models.md`; when the issue has none, the tier of its kind of change), so the batch's own context stays small. Brief it with:
- the issue's number and the absolute path of `train`'s SKILL.md (SKILL.md, Before starting, says where sensei's files are), and that it builds this one issue, not a batch;
- that the maintainer already approved the plan and the merge, so the plan's flowchart isn't drawn, that a blocker merged earlier in the batch is done, and that every other step runs: the branch from an up-to-date main and the claim, the sibling search, the changelog entry, the check, the reviews and the test for the issue's kind (SKILL.md, Kinds of change), started by the subagent itself, and bringing main in before the merge (`../../../shared/pull-requests.md`);
- what to do on the way (below), and to report back: the pull request, whether it merged, the check result, the reviews and tests run or approximated, the decisions taken, the new issues, what's left for real use and what wasn't verified.

The subagent handles what comes up on the way (below) and reports it. Wait for its report before starting the next issue: each one starts from the main the previous one left.

## On the way

- **A point the issue didn't decide** is decided by judgment, and the decision goes into the pull request (with local merge, the merge message) and the report, with the plan. So is what the form would otherwise put to the maintainer, within the issue's scope: a review finding that changes a decision, a finding you disagree with, the examiner's cuts (declined unless certain), a trigger suite's list, a newer comment that changes the issue. A conflict with a principle that the issue's Decisions don't settle isn't decided this way, and the request doesn't choose its way out, since the maintainer never saw the plan that proposes it: the plan doesn't hold (below).
- **Something outside the issue's scope** that would give a wrong result in real use (SKILL.md, Outside the change) becomes a new backlog issue, written without asking (`../../../shared/backlog.md`, Operations, Capture), since the request chose new issues over questions; when an open issue already covers it, a comment on that issue instead. What happened in the batch is its case. It isn't added to the batch. The rest goes under "Left for real use" in the report, as that section says.
- **A review or test that can't run** as the form says (e.g. `claude -p` fails to authenticate) is approximated with a subagent given the same inputs (where none can start, by reading only those inputs), and the pull request and the report say so.
- **An issue that can't be finished** (a test or the pull request's checks still failing after a second fix round, a plan that doesn't hold, a conflict that `../../../shared/pull-requests.md` sends to the maintainer) isn't merged. In GitHub issues, it gets a comment saying why; when what's missing is a decision or other work, that becomes a new issue. Keep its branch, so a repeated request tries again from it; in GitHub issues, release its claim (`../../../shared/backlog.md`, An entry, Taken). It and the issues it blocks are skipped, and the rest go on.

## Integration

With pull requests, each issue's branch is pushed, its pull request opened and merged (`../../../shared/pull-requests.md`). With local merge, each is merged into the local main with `--no-ff`, and nothing is pushed.

## The report

At the end, one message: a table of every named issue, then what was decided, created, left for real use and left unverified.

```
| Issue | PR   | Result                        |
| #210  | #213 | on main                       |
| #212  | —    | skipped: test failed → #217   |

Decided without asking: …
New issues: …
Left for real use: …
Not verified: …
```

With local merge, the PR column holds the merge commit.
