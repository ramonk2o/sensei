# Other kinds and requests

## A wording fix

Switch to an up-to-date main; with pull requests, create a short branch from it named after the fix. Check whether the same text repeats in another file, then edit and add a changelog entry if users could have noticed it (`../../../shared/changelog.md`). Commit, then run the check script (its path is in SKILL.md, step 5); if it fails, fix and amend. Report the fix. With pull requests, bring the branch in as `../../../shared/pull-requests.md` says, on the OK it names.

## A new skill or a rewrite

- **The case (step 1):** the concrete requests the skill must serve, in its users' words, and what a good result looks like for each. In a rewrite they include the case behind each old rule worth keeping, shown or told (`../../../shared/ready.md`): a rule with no case stays out, unless the maintainer explicitly keeps it.
- **The draft (step 4):** write it as `editing.md` says (A new skill starts minimal), then, before the commit, run the cold reader on the plan's requests (`testing.md`, A new skill or a rewrite), so the text is reinforced where it fails.

## Consistency audit

When the maintainer asks to check the whole plugin ("audit the plugin", "is everything consistent?"):
1. Run the check script (its path is in SKILL.md, step 5), plain and with `--scope-map`.
2. Start `sensei:sweeper` on each skill, or on the whole plugin when it is small. The base is "none", the files to read in full are all the skill's files, and the siblings are the other skills (see `review.md`, Starting them). Start `sensei:examiner` on each skill too: base "none", that skill's files, the other skills as siblings, the writing guide and the bar (paths in SKILL.md, step 6). Its cuts are the audit's pruning pass.
3. Read the scope map yourself for overlap: two skills whose descriptions claim the same request, or a skill whose opening doesn't say what it leaves to a sibling.
4. List what you found that passes the bar for findings (`../../../shared/findings.md`), grouped by skill and ranked, with a proposed fix for each, then each skill's cuts (`review.md`, Using the findings). For a conflict with a principle, the fix is the way out weighed as in `../../../shared/conflicts.md`. Edit nothing before the maintainer picks what to fix.

Each fix then goes through the form for its kind. The finding is its real case (SKILL.md, step 1). The cuts the maintainer picks for one skill go together as one behavior change, and also as a description change when a cut touches the description. The cuts are its case, and the maintainer's pick, which names exactly what to remove, approves its plan. Its cold reader compares the cut text with main (`testing.md`, Cuts from an audit).

## Recreating a skill from an old one

When the maintainer brings an older skill to rebuild (from another plugin or an earlier design), treat it as a reference, not text to copy.
- Read all of it. Say what works, what is surplus and what weighs too much.
- The requests the new version serves, the case behind each old rule worth keeping (A new skill or a rewrite, above) and the new skill's name are decisions: unless they're settled, step 2 sends it to `meditate`. The name is the `skills/<name>/` folder and the frontmatter `name`, which must match. The new text doesn't mention the old name.

Then it's a new skill, built minimal first (A new skill or a rewrite, above): plan, edit, check, both reviews and the trigger suite.

## Something that isn't a skill

For a hook, an agent, a command or an MCP server, load the matching skill of Anthropic's official plugin-dev when the session has it (hook-development, agent-development, command-development, mcp-integration), for the format and its rules. Keep the target's principles above its style advice. The form is the same: case, plan, branch, checks (validate covers these components), review by `sweeper`, and a test that fits the component. A change to the README or the manifests alone is a wording fix, or a behavior change when it alters what the plugin promises. A change to the target's `docs/principles.md` is a behavior change: plan, branch and the sweeper's review, since every skill is judged by it. It gets the cold reader only when a skill's text changes with it. When plugin-dev isn't available, use the current Claude Code documentation for the format, never memory.
