---
name: graduate
description: Releases a version of a skill plugin maintained with sensei: number, checks, tag and release zip.
disable-model-invocation: true
---

# Graduate

Releases what has reached main since the last version. People who installed the plugin get an update only when the version number in `plugin.json` goes up, so a release is what turns merged changes into something users receive.

Talk to the user in their language, in plain words: explain a term of the process the first time it comes up (`../../shared/glossary.md`) and name a principle by what it says, not by its number.

## 1. Read the state

- Read the project's CLAUDE.md for its documents language (for the changelog and commit messages; English if it names none), its tag format, its integration (local merge or pull requests), its commit rules and whether skills stand alone.
- Switch to main and make sure it's clean and up to date with its remote, if it has one.
- In pull request mode, list the open pull requests (`gh pr list --state open`).
- Read `CHANGELOG.md` and `../../shared/changelog.md`.
- If `[Unreleased]` is empty and the newest version's tag doesn't exist yet, that release stopped before tagging (a release pull request left open and merged since): say so and, on the user's OK, go on with that version from step 4.2. If the tag exists, say there is nothing to release, name the open pull requests, and stop.
- If `[Unreleased]` has entries and pull requests are open, show them and ask whether to wait for them before releasing. Go on only on the maintainer's OK.

## 2. Check

Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check.py --release`. Fix failures through `train`, or for a changelog structure problem through `log`, by the format in `../../shared/changelog.md`, before going on. Don't release over a failure.

## 3. Propose

Show in one message:
- **The number,** from the entries, by the rules in `../../shared/changelog.md` (The version number), with the reason ("a new capability in deck: MINOR").
- **The date:** today.
- **The summary sentence** for the version's heading.
- **The entries** that go into it.
- **What will happen:** the commit, the tag, the push, and the release page with the zips attached.

The user's OK to the number and the summary covers the whole release flow below, the release page included. If they asked for no zips or no release page, when invoking or here, leave that part out; anything else they change goes back to this step.

## 4. Release

1. **Commit on main**, one commit:
   - move the entries under `## [X.Y.Z] - YYYY-MM-DD` with the summary, leaving `[Unreleased]` empty above it (`references/release.md`);
   - bump `version` in `.claude-plugin/plugin.json`.

   Message: `Release X.Y.Z`. In pull request mode, make the commit on a `release-X.Y.Z` branch.

   Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check.py --release` on the commit (in pull request mode, on the `release-X.Y.Z` branch), before any tag or push. When it fails, tag and push nothing: fix what it names, redo the commit (`git commit --amend`) and run it again.

   In pull request mode, then bring the branch in as `../../shared/pull-requests.md` says, and go on from the merged commit. If the pull request is left open (a required review, or the maintainer merges on GitHub), stop before tagging and say what's left: a tag on a commit main doesn't have publishes a version main never had.
2. **Tag** it in the project's format:
   - `vX.Y.Z` by default, as an annotated tag;
   - `{name}--v{version}`: create it with `claude plugin tag --dry-run` and then `claude plugin tag`, which also checks that the manifests agree.
3. **Push** main and the tag (`git push`, `git push origin <tag>`). If the push is refused, stop and give the user the commands.
4. **Confirm** with `git log origin/main -1` and `git ls-remote --tags origin <tag>`, and give the hash.

## 5. Zips and the release page

Skip this step if the release page was left out (step 3). If only the zips were, publish the page with the notes alone.

Otherwise, build the zips from the tagged commit, in a temporary folder outside the repository:
- **When the skills stand alone** (CLAUDE.md says so): one zip per skill, named `<skill>.zip`, with the skill's folder at the root of the zip:
  ```
  git archive --format=zip --prefix=<skill>/ -o <tmp>/<skill>.zip <tag>:skills/<skill>
  ```
  Check that each zip lists `<skill>/SKILL.md`.
- **When they don't:** one zip of the whole plugin, named after `name` in `.claude-plugin/plugin.json`, with the plugin's files at the root of the zip:
  ```
  git archive --format=zip -o <tmp>/<plugin>.zip <tag>
  ```
  Check that it lists `.claude-plugin/plugin.json` and every `skills/<skill>/SKILL.md`.

If the session can publish a release on GitHub (`gh` is available and signed in), publish it with the version's changelog entries as notes and the zips attached. If a release for the tag already exists, attach the zips to it with `gh release upload <tag> <zips>` instead. Otherwise, deliver the notes ready to paste, the command, and the zips' paths.

## 6. Close

Say what was released, the version, the tag, the hash, and what's still for the user to do (publishing the release page, if it wasn't done and they didn't decline it). Remind them that users who installed the plugin get the update when Claude Code next refreshes the marketplace, or when they update by hand.
