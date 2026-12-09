# Changelog

All notable changes to this plugin are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html),
applied to how the skills behave.

## [Unreleased]

## [2.3.0] - 2026-12-09

`train` files a finding outside a change only when it would give a wrong result in real use, and lists the rest for you; the reviewers' bar for a finding lives in one shared place.

### Changed

- sweeper and examiner: the bar a finding must pass to be reported is stated once, in the plugin's shared folder, instead of in each agent's briefing; train and spar give both agents its path, and train's reviews and audit and spar's report read it there. Which findings are reported doesn't change.
- train: something found outside a change, by a review, a test or train's own reading, becomes a new issue (or a comment on an open one) only when it would give, or has given, a wrong result on a request a real user would send, in a batch and in a single run. The rest isn't filed: it's listed under "Left for real use" in the merge summary or the batch report, one line each, for you to promote. The cold reader is asked only for gaps that would lead to a different result for the person who asked.

## [2.2.0] - 2026-12-07

`train` shows a change plan as a flowchart, built from `explain`'s template now in the shared folder, `explain`'s step details open beside the chart, sensei no longer takes outside contributions, and asking for a case is simpler.

### Added

- train: the change plan for a new skill, a rewrite, or a change to a skill's flow (its steps, their order, its loops and forks) shows the whole skill as a flowchart, with the steps the change adds or alters marked, so you see how it will work before approving it. In a batch, where the plans aren't shown, no chart is drawn.

### Changed

- explain: its flowchart template, and how to fill and show it, move to the plugin's shared folder, so other sensei skills can draw a flow with it; the template can now mark a step as changed, with a ring around it and a legend entry in the reader's language. Explain's charts look as before.
- explain: a click on a step opens its details in a popover beside it, instead of a card below the chart, so a long chart and the step's details stay in view together; the chart opens with a hint to click a step, and the hint and close labels follow the user's language.
- graduate: runs the release check on the release commit before tagging and pushing, on the `release-X.Y.Z` branch before it's pushed in pull request mode; when the check fails, nothing is tagged or pushed and the commit is redone. After bringing main into a pull request's branch, train, graduate and prepare run again the check each ran on its change, which each names where it commits, instead of an unnamed "check script".
- meditate, train and log: an improvement to something that already works (a preview, an option, a shorter path) needs only its reason, not a case, even when it changes how a skill answers; a bare "improve it" gets its reason asked for once, and a reason that names an answer that went wrong still asks for the case. Principle 2 says the same.

### Removed

- Sensei no longer receives contributions: `train` stops offering to judge an issue or pull request from outside, `log` and the GitHub issues mapping drop a contributor's issue, and the changelog format no longer mentions a contributor's entry. The README's Contributing section becomes Reporting a problem, which asks to open an issue on GitHub. Your own issues and pull requests work as before.

### Fixed

- train and log: a change that goes against one of your plugin's principles is ready to build, not one that needs clarification: train's change plan proposes the way out and your answer to the plan chooses it, instead of the change going to `meditate` first. In a batch, where you don't see the plans, a conflict the issue doesn't settle still stops that issue.
- Sensei's glossary explains the case, and the reason that stands in for one, so the first time a skill such as `meditate` or `train` asks you for it, it says what a case is and why it matters the same way every time.
- help and explain: a bare "help" no longer starts `help`, and a question on how sensei's skills differ (e.g. train or meditate) starts it more reliably, answered with its tour as before; `explain` starts more reliably when a skill is named only by its name.
- train: when you tell what happened and quote the request, train goes on to the plan without asking you for an excerpt of the conversation; such a case is now marked "(no excerpt)" instead of "(hypothetical)", in train, log and meditate alike, and an older backlog entry marked "(hypothetical)" reads the same. The principles' first judging question asks whether the case was shown (a conversation or an excerpt) or told.
- explain: in another language, no text of the chart stays in English: each step's box shows only its number, its color and the details still saying who does it, and the names a screen reader gives the chart and each step, and the warning for a link to a missing step, follow the user's language.
- train and log: a request that leaves details of the wanted behavior open (what to offer, what to do when the user doesn't answer) is ready to build, not one that needs clarification: train's change plan lists them under "Proposed details", each with its default, and your answer to the plan settles them. Only what the plan can't propose, the case or the behavior wanted when the request doesn't state it, or a change larger than one pull request, goes to `meditate`, and an open question in a backlog entry that the plan can answer no longer labels it as needing clarification.
- meditate, train and log: when you answer the question for the case with only an account of what happened, the follow-up asking what was typed, or what you would type, is part of that one ask, not a second one; if your answer to it still quotes no request, that is recorded as your decision to go without a case, with your account kept in the entry as context after "No case recorded", and the case isn't asked for again.

## [2.1.0] - 2026-12-04

`explain` is a new skill that shows how any skill works as a flowchart, sensei checks for a newer version the first time it runs in a session, and `train` can build several issues in one batch.

### Added

- explain: a new skill that shows how any skill works, named by its name, folder or SKILL.md path. It reads the skill and the agents, scripts and references it points to, and answers in your language with a clickable flowchart in the chat, drawn from a template with every step, who does it, every loop back and every fork, where a click opens the step's card and Previous and Next walk the steps, plus a short text for what the chart doesn't show. Without an inline visual tool it saves an HTML file and says where. It changes nothing in the skill or its project. `help`'s tour and README list it.
- The first time a sensei skill runs in a session, typed or chosen by Claude, sensei checks the marketplace it was installed from for a newer version; when there is one, Claude asks whether to update before doing the request, and on yes updates it and asks you to run `/reload-plugins` and repeat the request. Up to date, offline or declined, the request goes on with nothing said, and the check doesn't run again in that session.
- train: when you name several issues and ask to take them to main without stopping, it builds them as a batch, one at a time in blocked-by order, each by a subagent on the issue's model tier with its own check, reviews and test, and merges each without asking for the plan or the merge. A point an issue didn't decide is decided and recorded in its pull request; what falls outside an issue's scope becomes a new issue; an issue that can't be finished is skipped with the ones it blocks; repeating the request doesn't redo merged issues. It ends with one report.

### Changed

- Principle 8 now says that a fact several skills use lives once in the plugin's `shared/` folder, extracted by section, and that no skill reads another's folder; the same guidance now goes to the plugins sensei maintains. meditate recommends a `shared/` folder when planning a plugin whose skills share content (a shared file gets its own backlog entry, no longer "kept" by one skill), prepare's CLAUDE.md template and the principles file's rounds name it, the writing guide's Layers and the glossary describe it, and the examiner and the sweeper flag a pointer into a sibling's folder. Creating a GitHub issue and changing its labels or blockers move from `log`'s references to `shared/issues.md`, so meditate no longer points into `log`. The check script warns, without failing, when a skill or one of its references points into a sibling skill's folder, and suggests `shared/`; a run over sensei finds none.
- meditate, prepare and train: content several skills use moves out of one skill's references into `shared/`: the round and reply format (`shared/rounds.md`, from meditate's steps), the principles file (`shared/principles-file.md`, from prepare's references) and the way out of a change that conflicts with a principle (`shared/conflicts.md`, from train's references). meditate no longer points into prepare's or train's references or prepare into meditate's SKILL.md, and principle 3 points to the round format instead of restating it. No skill answers a request differently.
- The changelog format (the file, the entries, the version number and the conflict rule after parallel branches) moves from `log`'s references to `shared/changelog.md`; train, graduate, prepare and log point there, as does principle 8, and train's pull-request reference keeps only its release-branch exception to the conflict rule. The steps that move the entries at release move to `graduate`'s references, since only graduate uses them. No skill answers a request differently.
- The GitHub issues mapping (how an entry maps to an issue, writing to issues, checking for duplicates, a contributor's issue) moves from `log`'s references to `shared/issues.md`; meditate, train, prepare and log point there, and `log` keeps only its operations on issues. The migration of a backlog to issues, which only `prepare` runs, moves to `prepare`'s references. `Closes #<number>` is stated once, in the mapping, and train's pull-request reference points to it. Checking for duplicates now says what a match that is already done leads to: the change exists, so nothing is written unless you say it still happens, which makes a new issue naming the done one; a discarded match comes back only on your word. No other skill answers a request differently.
- The pull-request steps move from train's references to `shared/pull-requests.md`, which train, graduate and prepare point to; a contributor's pull request stays in train's references. The writing guide splits: The reader, Lean and Layers move to `shared/writing.md`, which train, spar and the reviewers spar and train start use; what only train uses (Fix the case, not the example, A new skill starts minimal, Draft then reread) stays in train's references as `editing.md`. graduate, prepare and spar no longer point into train's references. No skill answers a request differently.
- The glossary moves to `shared/glossary.md`, a folder at the plugin's root for content several skills use, and every skill points there; its Model tier entry points to the tiers table instead of listing the tiers. No skill answers a request differently.
- The check script checks the pointers in a plugin's `shared/` files and accepts pointers into `shared/` from skills and references, each resolving from the file that names it; a branch that changes `shared/` needs a changelog entry.
- meditate and log: a change that needs only its reason gets its behavior framed by what each skill involved holds, states or points to after it, and which kind of request gets a different answer, without inventing a request; its acceptance criteria are yes-or-no statements about the text. A change made for the plugin's structure takes the type `debt`, even when it alters how a skill answers.
- meditate, train and log: the rule on when a change needs a case, and when its reason is enough, is stated in one place, the Ready test, and the others point to it, as does principle 2; no skill answers a request differently.
- The backlog format (each entry and its fields, the `backlog/` folder, the older BACKLOG.md form, and the Capture, What's next and Done operations), the Ready test with what counts as a case, and the model tiers table move from `log`'s references to `shared/backlog.md`, `shared/ready.md` and `shared/models.md`; meditate, train, prepare and log point there, as do principle 2 and the glossary. `log` keeps only listing, discarding and cleaning up the backlog in its own references. Claiming an entry (Taken) and closing it (Done) are each stated once, and train points to them. No skill answers a request differently.
- meditate, train and log: a change made for the plugin's structure (a skill that knows another's internals, a rule repeated across skills) needs only its reason, not a case, even when it alters how a skill answers; a reason that names a task still asks for the case. The case is asked for at most once: when you say there is none, that is recorded as your decision and not asked again. Principle 2 and the principles `prepare` writes say the same.
- train: before merging a pull request, it brings main into the branch, keeps both sides of a CHANGELOG.md conflict, runs the check script again and pushes, so a pull request merges cleanly after others reached main in parallel.

## [2.0.1] - 2026-11-28

The check script's release mode now passes right after the release commit.

### Fixed

- The check script's release mode no longer fails on an empty `[Unreleased]` right after the release commit: an empty `[Unreleased]` means nothing to release only once the newest version is tagged.

## [2.0.0] - 2026-11-27

`introduce` is renamed `help`, a change that only renames something needs just its reason instead of a case, and `spar` runs only when called by name.

### Changed

- **Breaking:** `introduce` is now `help`, invoked as `/sensei:help`, since the old name was hard to remember. `/sensei:introduce` no longer exists; the glossary moves to `skills/help/references/glossary.md`.
- A change that doesn't alter how a skill answers a request, such as a rename, needs only its reason, not a case: `train` and `meditate` ask for the reason once instead of a case, and the entry records `Reason: …`. An impression about how a skill answers still asks for the case.
- `spar` runs only when called as `/sensei:spar`, like `prepare` and `graduate`. A request in words to judge a skill ("is my skill any good?") now gets a short answer from `help` naming `/sensei:spar`.

## [1.1.0] - 2026-11-26

`train` now writes output that always follows the same format as a template filled by a script, so the model only adds what needs judgment.

### Changed

- `train`'s writing guide: output that always follows the same format is a template in `assets/` filled by a script, with the model adding only what needs judgment; a command run when a skill loads (`` !`command` ``) is used only when every run needs it, it can't fail and it's pre-approved, and otherwise runs as a step. The `examiner` reports a fixed-format output rebuilt by hand on every run as mechanical work.

## [1.0.0] - 2026-11-24

First stable release: sensei now explains its terms in plain words, with a glossary in `introduce` that also answers "what is X?" questions, and `train` claims a backlog entry while building it so parallel sessions don't take the same one.

### Changed

- Sensei's principles now ask for plain words with the user: a term of the process is explained the first time it comes up, and a principle is named by what it says. `introduce` holds a glossary of sensei's terms, git and GitHub, and a skill's parts for these explanations.
- Every skill that talks to the user now carries the plain-words rule in its "Talk to the user" line (`train` gains the line), pointing to the glossary.
- `prepare`: the principles round first says what principles are and why they're settled now, and the review explains in one plain sentence what each backlog and integration option means day to day.
- `train`: the change plan says why each new file lives in its folder and quotes each principle it touches, and the merge request explains the branch and the pull request in plain words.
- `introduce`: answers a question about a term of the process or a skill's parts ("what is a pull request?", "what goes in references?") from its glossary, without the tour.
- `meditate`: the first round says how rounds work, each question is asked by what it changes in the user's work, and before the issues are listed it explains what the split is for and what an issue, "blocked by" and the model tier mean.
- `train` claims a backlog entry when it starts building it (an assignee in GitHub issues, a branch named after the entry's number in `backlog/`), releases the claim when the work stops without a merge, and stops before building an entry another session took, unless the maintainer says to go on; `log`'s What's next no longer offers a taken entry as the one to take next.
- `meditate`: when a decision is the shape of an output, each option is shown as a short sample instead of described.
- `meditate`: planning a new plugin now records each out-of-scope item as a discarded backlog entry with its reason, so a later idea that was already ruled out is found.
- `meditate`: while an agent looks up a fact, the round asks the decisions that don't depend on it instead of waiting for the lookup.

## [0.14.1] - 2026-11-24

`train`'s cold reader now also runs each case on the text from main, so a change the old text already covered is caught before it's merged.

### Changed

- `train`'s cold reader for a behavior change also runs each case on the text from main, in parallel. When the old text already does what the change wanted, the merge summary says so and proposes removing the added text.

## [0.14.0] - 2026-11-20

Planning rounds put each recommended answer on its own line and accept it unless you contest it, and the README now opens with a guide for newcomers.

### Changed

- The README starts with a guide for newcomers: what skills and plugins are, where to start, the cycle step by step and what to say day to day, with the technical details moved to the end.
- `meditate` gives each question in a round a short title and its recommended answer on a line of its own, and a reply accepts every recommendation it doesn't contest, so you answer only what you disagree with. `prepare`'s rounds on the principles take the same form.

## [0.13.0] - 2026-11-19

Sensei can now introduce itself to newcomers and evaluate a skill made elsewhere, and the check script can check a single skill folder.

### Added

- `introduce` presents sensei to someone new to it: the cycle, a table of the skills with how to call each, and the next step for the current folder, in the user's language.
- `spar` evaluates one skill made outside sensei, in any folder and with no setup: a loose folder, a `.skill` file or a skill in a plugin. It runs the check script and the `examiner` review (and `sweeper` when the skill has siblings), judged by the plugin's principles or `train`'s writing guide, and reports the findings, the cuts, what recreating it with sensei would change and the next step. It writes nothing.
- The check script fails when a file marked `<!-- sensei:listing -->` doesn't name every skill of the plugin, as it already does for the README.
- The check script checks one skill folder with `--skill <folder>`, loose (`SKILL.md` at its root) or inside a plugin, with no plugin around it: frontmatter, name, sizes and the files it points to, with limits from the plugin's principles or the flags. It skips the listings, changelog, git and `claude plugin validate`, and with `--scope-map` prints that one skill.

### Fixed

- `prepare` turns off a prefixed skill, such as one synced from claude.ai, with a deny rule in the local settings, which blocks it in the terminal and the desktop app alike, and on a re-run proposes replacing a `skillOverrides` entry an earlier run wrote for one. It now always recommends turning off a skill that claims writing or improving skills.

## [0.12.0] - 2026-11-18

Train checks before it builds: a hypothetical case needs a request to test on, an entry's open blockers and a matching backlog entry stop or redirect it, and the skills share one term for what needs clarification and one way to write paths in references.

### Added

- `train` checks a backlog entry's blockers before planning. An open blocker stops it without starting `meditate`: it names the open blockers and points to the next entry with none. It goes on only on the maintainer's explicit word, recorded in the plan. A discarded blocker doesn't block, and `train` says it was discarded.
- Before judging a request with no backlog entry, `train` looks for an open entry it matches. When one does, it names the entry and asks whether the request is that entry; on yes, the new account joins the entry's case and `train` goes on from the entry, its blockers included. `log`'s Capture now says what merging a capture into a similar entry means: the new account joins that entry's Motivation, and its readiness is set again.

### Changed

- The skills name what goes to `meditate` instead of being built with one term, "needs clarification", the readiness label's: a change plan can't be written without a decision of the maintainer's, or the change doesn't fit one pull request. `log`'s Ready test defines it, now for a request with no entry as well as for an entry, and an entry too big for one pull request needs clarification too. `train`'s gate points to it; `train`'s and `meditate`'s descriptions and openings, `log`'s opening, the README and the CLAUDE.md that `prepare` writes use it.
- A path in a skill's `references/` file resolves from that file (`../../log/references/…`), as one in SKILL.md resolves from the skill's folder. Sensei's references follow this, and the check script fails a path in `references/` that resolves only from the skill's folder, in any plugin it checks, giving the path to write instead.
- `log` defines an open blocker once. In GitHub issues it is an open issue in GitHub's blocked-by relationship, and a Blocked by line in the body counts only when that relationship isn't available. In `backlog/` it is an entry file that exists with `status: open`. "What's next" and `train` both use this definition.

### Fixed

- A hypothetical case now needs a request: `log`'s Ready test, and `train` and `meditate` with it, count the maintainer's account only when it quotes at least one request in the words the user typed or would type, and otherwise ask for them without proposing one. Every request in an entry's Motivation is quoted whole. `train`'s cold reader runs on that request; when the maintainer decided to go without a case, it judges each acceptance criterion instead, and the merge summary says no request was tested.

## [0.11.0] - 2026-11-18

Sensei clarifies before it builds: meditate plans changes as well as new plugins and splits them into ready issues, train builds only what is ready, and log keeps readiness, blockers and a model tier for each entry and says what to take next.

### Added

- `log`'s backlog format defines when an entry is ready: it has its case (or the maintainer's explicit decision to go without one), the expected behavior, acceptance criteria and no open questions; any other entry needs clarification. `meditate` leaves for later a skill whose entry couldn't be ready.
- `log` labels each backlog entry `ready` or `needs-clarification` by that test and tells the maintainer what an unready entry lacks. Entries gain three fields: acceptance criteria, the entries they're blocked by (GitHub's own blocked-by relationship when it's available) and a model tier (light, medium or strong), which one reference maps to current models.
- Asked "what's next?", `log` shows the ready entries in the order to take them (blockers first, then bugs, ideas and debt, oldest first) with their tier and open blockers, then the entries that need clarification and what each lacks, and suggests the one to take next.
- `meditate` also plans a change to an existing plugin, not only a new one: it reads the project's facts, principles, the skills involved and the backlog entries about the change, settles its case and every decision it needs, and writes the issues where the project keeps its backlog, rewriting in place an entry the change came from. The model can now start it, so asking to plan a plugin or to think a change through before building it is enough.
- `train` makes the acceptance criteria of the backlog entry a change came from part of its test: a case reaches each one, and the test fails when the result doesn't meet it.
- `prepare` sets up the backlog's home for `log`'s format. With the backlog in GitHub issues, it creates the `ready` and `needs-clarification` labels the repository lacks, with descriptions. Otherwise it creates the `backlog/` folder. An existing BACKLOG.md moves, on the maintainer's OK, into one `backlog/` file per entry or into issues, each entry given a readiness label by the Ready test and a model tier, discarded entries kept as discarded. A re-run leaves an existing label, folder or moved entry as it is and creates only what's missing.

### Changed

- `train` builds only what is ready. Before its plan it asks whether it can write the plan without asking the maintainer for a decision and whether the change fits one pull request; if not, it says what is missing and starts `meditate` on the request, and a small, clear request still goes straight to the plan. The rounds of questions leave `train`, so `meditate` is the one place a change is clarified.
- `meditate` keeps an explicit tree of decisions: each round asks the decisions whose prerequisites are settled, up to five, each worded as a recommendation that "yes" accepts, and facts about the repository or the environment are looked up instead of asked. It then splits what was settled into issues that `train` builds one run and one pull request at a time, usable on their own, preparatory work first and expand–migrate–contract for a change across the whole plugin, each with acceptance criteria, blockers and a model tier, and one OK covers the understanding and the split. A new plugin's plan is written as numbered `backlog/` files in build order instead of BACKLOG.md.
- Sensei prefers a real case instead of requiring one. When the maintainer has only an account of what happened or a request they expect, `train`, `log` and `meditate` accept it as a hypothetical case and record it as such, so the first real case can overturn it; going without any case is the maintainer's explicit decision. An impression still only leads to asking for the case, and `meditate` asks for a missing case without proposing one, not even as an example request.
- Outside GitHub issues, `log` keeps the backlog in a `backlog/` folder instead of one BACKLOG.md: one numbered file per entry, with its title, type, labels and status in frontmatter, mirroring an issue, so entries refer to each other by number the same way in both. A discarded entry keeps its file with `status: discarded`. An existing BACKLOG.md is still followed as it is until it's moved. `meditate` puts the good result for each request of a new skill under the entry's acceptance criteria.
- `prepare` writes `backlog/` instead of BACKLOG.md as the CLAUDE.md's Backlog fact outside GitHub issues, and takes a `meditate` plan's skills from the area labels of the `backlog/` entries, in number order. A plan in an older BACKLOG.md is still accepted.
- The skills route the maintainer's requests to each other, so they needn't know which skill to call. `train`'s description now says that an unclear request goes on to `meditate`; `log`'s names noting ideas, bugs and debt, the `backlog/` folder and "what's next?"; `meditate`'s opening says it settles every decision in rounds, for a change that isn't settled or spans several PRs, and that `train` starts it on a request that needs clarifying; `log`'s opening says that planning a change that isn't settled or spans several PRs belongs to `meditate`; `prepare`'s opening lists `meditate` among the skills it prepares a repository for; the README says that there's no need to pick between `train`, `meditate` and `log`. The CLAUDE.md that `prepare` writes, and sensei's own, route planning to `meditate` and "what's next" to `log`.

## [0.10.0] - 2026-11-18

Train settles what a skill's model really has when it runs, and its light paths stay light: wording fixes reach main in pull request mode, and agent descriptions are held to the skills' limit.

### Changed

- A wording fix in `train` starts from an up-to-date main. In a project that integrates through pull requests, it goes on a short branch and pull request, and the one OK to the reported fix covers the push, the pull request and the merge. A typo in a description is now a wording fix.
- The `sweeper`'s and `examiner`'s descriptions say only what each agent does and when it's used (149 and 192 characters, down from 528 and 613); what each review checks stays in its body. The check script now holds agent descriptions to the same `description_chars` limit as skills, and `train`'s writing guide states the rule for the agents of maintained plugins.
- `train` settles once what the model running a skill has: the skill's SKILL.md and what its text sends the model to read, with a project's CLAUDE.md counting only for the facts the skill names there, never the plugin repository's own. The one-source test uses it, so a cut no longer leans on a CLAUDE.md the skill's users don't have, and the cold reader gets it for the case's path, so a change to a reference alone is tested with the SKILL.md that routes to it and the project facts it reads, nothing more. The `sweeper` also reads the SKILL.md of every skill whose references changed.

## [0.9.0] - 2026-11-16

Skills get leaner: train writes and checks text against sentence-level tests and proposes cuts from the examiner, and every SKILL.md is shorter with the same behavior.

### Added

- The check script prints each changed SKILL.md's and description's size and growth against main, and `train`'s change plan states the size effect and, when text is added, what was considered for removal.
- The `examiner` lists, apart from its findings, the sentences that fail the writing guide's no-op or one-source test, and `train` shows them as cuts the maintainer picks. Every consistency audit runs the `examiner` on each skill as a pruning pass; the cuts picked for a skill are their own case and plan, and go through a branch, the sweeper's review and a cold reader that compares the cut text with main, putting back a cut that changed the answer.

### Changed

- `train` writes and changes skill text against six tests run on each sentence (no-op, branch, one source, positive, one word, why) instead of general advice to cut. A reason is kept where the model must generalize a judgment and dropped from mechanical steps, and the `examiner` asks for reasons accordingly.
- Descriptions are shorter: what the skill does, one trigger per kind of request and the sibling that takes neighboring requests, without the flow; a skill only the user can invoke gets one line for the menu. `prepare` now recommends a 300-character limit instead of 600, and sensei's own five descriptions follow the rule.
- `train`'s SKILL.md is over a fifth shorter, with the same behavior: the steps for a wording fix and for a new skill or a rewrite moved to its `modes.md` reference, the ways out of a conflict with a principle to a new `conflicts.md`, and text that restated its references or the project's CLAUDE.md was removed.
- `prepare`'s SKILL.md is about a fifth shorter, with the same behavior: what differs when the plugin is sensei itself moved to a new `sensei-itself.md` reference, the exact settings rules (attribution, what never to allow, the local file's entries) to `settings.md`, and each step's behavior on a re-run is stated once, in that step.
- `meditate`'s and `graduate`'s SKILL.md are shorter, with the same behavior: text that restated their references (`backlog.md`, `principles.md`, `pull-requests.md`, the check script's output) or another step was removed, and `graduate` states once how it finishes a release that stopped before tagging and when the zips or the release page are left out.
- `train` builds a new skill or a rewrite minimal first: the first draft holds only the flow, the gates before costly or irreversible actions, what the model can't know and a step that checks the result, and a cold reader run on each request from the plan decides what else earns text. After a failure, it sharpens or replaces the sentence that is there before adding one.

## [0.8.0] - 2026-11-13

Sensei works with GitHub: pull requests and issues for the backlog become the recommended flow, and prepare and graduate handle new plugins, general code-review skills and open pull requests with more care.

### Added

- `log` can keep the backlog in the repository's GitHub issues instead of BACKLOG.md: areas and types become labels, discarding closes the issue as not planned, and a done entry closes with `Closes #N`; a contributor's accepted issue is the entry itself.
- `prepare` offers to create a private GitHub repository when the project has no remote and `gh` is signed in, and moves an existing BACKLOG.md to issues when the backlog goes there.
- `train` and `graduate` follow a written pull request flow: push the branch, open the pull request and merge it with a merge commit, each step on the maintainer's OK; `graduate` stops before tagging when a release pull request is left open, and finishes that release on its next run once it's merged.

### Changed

- `prepare` recommends pull requests and a backlog in GitHub issues when the repository is on GitHub and `gh` is signed in, keeping local merge and BACKLOG.md otherwise; a re-run on a project set up for local merge offers the switch.
- `prepare` recommends that skills don't stand alone when the plugin has no skills yet, writes no `enabledPlugins` entry (and no empty local settings file) for a plugin that isn't installed, and no longer counts general code-review skills as conflicts.
- `graduate`, in pull request mode, lists the open pull requests: it asks whether to wait for them before proposing a release, and names them when there is nothing to release.
- The principles recommend the remote host's CLI when it's installed and signed in, instead of treating it only as an option.

## [0.7.0] - 2026-11-10

A new skill, meditate, plans a plugin from an idea, and prepare builds on its plan and handles already set-up repositories and conflicting skills with more care.

### Added

- `meditate` plans a new plugin from an idea: it interviews the user about who the plugin serves and the requests it must answer, decides the skills and their borders, settles the principles and the build order, and writes `docs/principles.md` and one backlog entry per skill. Run it with `/sensei:meditate`.

### Changed

- `prepare` gives each fact the repository doesn't answer a recommended value in its review (the author from git config, no trailers, `vX.Y.Z` tags, local merge) and recommends size limits of 4000 tokens and 600 characters, with the reason.
- `prepare` re-runs every step on an already set-up repository and proposes only what differs, including both settings files; it keeps the project's subject wording and every fact line as written, proposing only what the current template adds, and stops in a line when nothing differs.
- `prepare` takes a new plugin's name, purpose and skills from a `meditate` plan when there is one, and recommends `meditate` first for a plugin with more than one skill or an open scope.
- `prepare` turns off a conflicting skill inside a plugin on its own, with a deny rule in the local settings, instead of the whole plugin; a skill that only overlaps the maintained plugin's subject is mentioned but not a conflict, and a re-run lists the conflicts still on by name, without recommending them again, so the user can turn off one installed since.
- A skill not built yet starts from concrete requests it must serve, in its users' words: `train` asks for them for a new skill, and backlog entries for planned skills record them as their Motivation.

### Fixed

- `prepare` adds ask rules for the destructive forms of the git commands it allows (deleting or forcing tags, forcing or discarding changes on switch, amending a commit), so they keep prompting, and no longer allows `git archive`. `graduate`'s release zips and `train`'s amend of a wording fix now ask once.

## [0.6.0] - 2026-11-09

Releases publish their GitHub page with the zips attached by default.

### Changed

- `graduate` creates the GitHub release page with the zips attached as part of the release, instead of offering it, and leaves the zips or the page out only when the user asks.

## [0.5.1] - 2026-11-09

The check script's release validation finds the repository root again for plugins in sub-folders.

### Fixed

- The check script's release validation no longer reports a missing README for a plugin in a sub-folder whose README is at the repository root.

## [0.5.0] - 2026-11-08

Principle conflicts are weighed instead of defaulting to an exception, and releases of plugins whose skills don't stand alone ship a zip of the whole plugin.

### Changed

- When a change goes against a principle, `train` weighs changing the proposal, changing the principle or an exception by what the principle protects, and recommends one, instead of defaulting to an exception. Audits, contributor reviews and the reviews of a change weigh their principle conflicts the same way, and a change to the target's principles goes through a plan, a branch and the sweeper's review.
- `graduate` ships one zip of the whole plugin with each release when the skills don't stand alone, instead of none.

## [0.4.0] - 2026-11-08

Reviews and audits report only what changes how a skill runs, and an audit can review architecture too.

### Changed

- A consistency audit that asks about architecture or design also runs the examiner on each skill. A fix picked from an audit uses the finding as its real case, without asking the maintainer for another example.
- Reviews report only what changes how a skill runs on a realistic request. The sweeper, the examiner and the cold reader leave out wording, style, cost that breaks no limit and edge cases no real user would send, and `train` drops any finding below that bar before showing the review or an audit to the maintainer.

## [0.3.0] - 2026-11-08

Skills and agents get English names that keep the dojo analogy, a breaking change: the old commands no longer work.

### Changed

- Skills and agents have English names: hajime → prepare, kanban → log, kata → train, shodan → graduate, shihan → examiner, soji → sweeper. The old names no longer work: the commands are now `/sensei:prepare` and `/sensei:graduate`. In a repository set up with an earlier version, run `/sensei:prepare` again to refresh its CLAUDE.md.

## [0.2.0] - 2026-11-07

hajime sets up existing repositories and sensei's own repository correctly, with a check script permission that works.

### Fixed

- hajime: writes the check script's permission with a wildcard path that matches every installed version, because permission rules don't expand `${CLAUDE_PLUGIN_ROOT}`.
- hajime: adds missing lines to an existing `.gitignore`, turns off a conflicting skill that has no plugin with `skillOverrides`, keeps the maintenance section of sensei's own CLAUDE.md on a re-run, and suggests trying a change from another folder.
- The check script accepts a pointer to a file at the plugin's root, such as `scripts/check.py`.
- hajime: in sensei's own repository, keeps the installed copy on, because it does the maintenance, and suggests `--plugin-dir` only for trying a change.

## [0.1.0] - 2026-11-07

The first version: the whole maintenance cycle, from setup to release.

### Added

- First version of the plugin: hajime (setup), kanban (backlog and changelog), kata (creating and changing skills), shodan (releases), the shihan and soji review agents, and the check script.
