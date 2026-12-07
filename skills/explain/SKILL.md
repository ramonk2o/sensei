---
name: explain
description: Shows what any skill, by name or path, does and how, as a clickable flowchart in the chat plus a short text: steps, who does each, loops and forks; changes nothing, e.g. 'explain what skills/outline/SKILL.md does, step by step'. Not for judging a skill (/sensei:spar) or presenting sensei (help).
---

# Explain

Shows how one skill works, so its reader sees the order, the loops and the forks without reading its files. It reads the skill and writes nothing in its project. Judging a skill belongs to `/sensei:spar`, presenting sensei to `help`.

Talk to the user in their language, in plain words: explain each term the first time it comes up (`../../shared/glossary.md`).

1. **Find the skill** from its name, folder or SKILL.md path; when several match, ask which. Read its SKILL.md in full and every agent, script, reference and asset it points to. Run nothing.
2. **Map it** as steps. For each: who does it (a `who` from `../../shared/flowchart.md`), what happens, what comes out, what happens if it fails, and where it goes next. Every return to an earlier step is a loop; every decision is a fork with a label per branch, including a retry that ends in delivery. Where the files don't say, say so in that field (the template's `unknown` text, step 3); never fill the gap.
3. **Fill the template** with the map and show it, as `../../shared/flowchart.md` says. Never set `changed`: the chart shows the skill as it is.
4. **Write the short text:** one sentence on what the skill is for and what it leaves out, the rules that hold all along, the special cases, and what the files leave unclear. No step-by-step in prose.
5. **Before sending,** check that every loop and fork the files describe is an arrow in the chart.
