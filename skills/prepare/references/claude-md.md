# The CLAUDE.md `prepare` writes

The CLAUDE.md has three parts. The first two are fixed, copied as written below. The third is the project's facts, discovered in the repository or asked. The cycle's steps live in sensei's skills, not here, so an update to sensei reaches every project. Keep the file short: it loads in every session in the repository.

## Template

```markdown
# <Plugin name>

<One sentence: what the plugin is and who it's for.>

## Maintenance with sensei

This repository is maintained with the sensei plugin. If sensei is installed:
- creating or changing a skill, judging an issue or pull request, or auditing consistency: the `train` skill, which sends a request that needs clarification to `meditate`;
- planning a plugin, or a change that needs clarification (not settled, or more than one pull request): the `meditate` skill;
- the backlog (noting, what's next) and CHANGELOG.md: the `log` skill (`train` writes its own changelog entries);
- releasing a version: `/sensei:graduate`.

Other skills or plugins that write skills or manage these files don't apply in this repository. Without sensei, follow `docs/principles.md` and keep CHANGELOG.md in the Keep a Changelog format.

**The skills are the object of the work here, not tools.** When the conversation is about the plugin's subject (<the subject, e.g. "prompts, projects and knowledge files">), it's about improving the skills. Don't run a skill's flow unless explicitly asked to use it.

## Project facts

- **Documents:** English. <or the language the maintainer asked for>
- **Principles:** `docs/principles.md`. Every change is checked against them.
- **Skills stand alone:** <yes: each skill reads nothing outside its folder, so a shared rule is written in every skill that needs it, and each release ships one zip per skill | no: content several skills use lives in the plugin's `shared/` folder, and each release ships one zip of the whole plugin>
- **Validate:** sensei's check script on every change (it runs `claude plugin validate` on the last commit); `--release` at release, which adds `--profile directory`.
- **Commits:** <author, if fixed>; <trailers: none | the environment's default>.
- **Integration:** <pull requests: push the branch, open the pull request and merge it with a merge commit, each on the maintainer's OK | local merge with `--no-ff`; push main when the maintainer says so or at release>
- **Backlog:** <GitHub issues | backlog/>
- **Tags:** <`vX.Y.Z` | `{name}--v{version}` with `claude plugin tag`>
- <Each rule specific to this repository, one line each.>
```

## Filling the facts

- **Look before asking.**
  - Existing tags (`git tag`) give the tag format.
  - The git log gives the commit author and whether trailers appear.
  - The README's install section says whether there are per-skill zips.
  - The principles say whether skills stand alone.
- **A fact the repository doesn't answer** (a new plugin, or one with no tags yet): don't ask a separate round. Give it a recommended value in step 7's review, saying where it came from:
  - author: `git config user.name` and `user.email`; when they're empty, ask for it in that same review;
  - trailers: none, since users read a public plugin's history and a tool's trailer on every commit is noise;
  - tags: `vX.Y.Z`, or `{name}--v{version}` when `marketplace.json` lists more than one plugin;
  - integration and backlog: from where the repository lives, as `github.md` says: pull requests and GitHub issues on GitHub with `gh` signed in, local merge and `backlog/` otherwise. While entries still have to move, the Backlog fact stays where they are, as `backlog.md` says;
  - skills stand alone: what the principles say; when they don't, the value that matches the skills as they are (no, if any reads outside its folder); with no skills yet, no: one zip of the whole plugin works with one skill or many, while yes forces every shared rule to be copied into each skill, so recommend no, with `shared/` created when the first fact two skills use appears, and the maintainer can change it in the review.
- **Repo-specific rules** come from the old process document, if any: a reference repository to read but never change, a reminder owed to another project, a file that must stay in sync. Keep each one as one line, with its reason when the reason isn't obvious.
- **Leave out:**
  - the cycle's steps, because the skills own them;
  - personal preferences, such as the language to talk in or how the maintainer likes answers, which go to the user-level CLAUDE.md;
  - anything already in `docs/principles.md`, except whether skills stand alone, which `train` and `graduate` read here.

## An existing CLAUDE.md

Don't overwrite it. Show what changes, section by section: what's added, what the new text replaces, what stays. Keep everything project-specific that's still true. On a re-run of `prepare`, refresh the "Maintenance with sensei" section from the template above, carrying over the project's own subject wording in place of the placeholder. In "Project facts", keep each line as the project wrote it: never remove a path, a reason or a clause from it, because what looks like sensei's wording may be the project's own rule. Propose only two kinds of change, and show each in step 7 (the switches that `github.md` and `backlog.md` offer, to pull requests, to issues and to `backlog/`, are value changes): an addition, meaning information the current template's line holds and the project's line doesn't state in any wording (such as `--release` on the Validate line, or the author's name from the git log), since the same fact in other words is not a difference; and a value change where the repository now says something different.
