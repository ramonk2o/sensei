---
name: explain
description: Shows what any skill, by name or path, does and how, as a clickable flowchart in the chat plus a short text: steps, who does each, loops and forks; changes nothing, e.g. 'explain what skills/outline/SKILL.md does, step by step'. Not for judging a skill (/sensei:spar) or presenting sensei (help).
---

# Explain

Shows how one skill works, so its reader sees the order, the loops and the forks without reading its files. It reads the skill and writes nothing in its project. Judging a skill belongs to `/sensei:spar`, presenting sensei to `help`.

Talk to the user in their language, in plain words: explain each term the first time it comes up (`../../shared/glossary.md`).

1. **Find the skill** from its name, folder or SKILL.md path; when several match, ask which. Read its SKILL.md in full and every agent, script, reference and asset it points to. Run nothing.
2. **Map it** as steps. For each: who does it (`skill`, `script`, `agent` or `user`), what happens, what comes out, what happens if it fails, and where it goes next. Every return to an earlier step is a loop; every decision is a fork with a label per branch, including a retry that ends in delivery. Where the files don't say, say so in that field (`unknown` text, step 3); never fill the gap.
3. **Fill the template.** Copy `assets/flowchart.html` and replace only the JSON inside `#flow-data`; the template draws and places everything. Each step is `{"id", "who", "title", "what", "out", "fail", "next": [{"to", "label", "loop": true}]}` (`label` and `loop` only where they apply; a step without `next` flows to the one below, an empty `next` ends the chart, and list the steps so that every link that isn't a loop goes to a later one). The template's fixed texts are English; when the user speaks another language, add a `labels` object to the JSON with these keys translated: `skill`, `script`, `agent`, `user`, `back`, `who`, `what`, `out`, `fail`, `goes`, `end`, `prev`, `next`, `hint`, `close`, `chart`, `badnext`, `unknown`, and write `unknown`'s text wherever a step's field is unclear. Show it with the session's inline visual tool when it has one. Otherwise put `<!doctype html><meta charset="utf-8"><meta name="color-scheme" content="light dark">` before it, save it as an HTML file outside the project (the session's scratch folder when it has one) and tell the user its path and that a browser opens it.
4. **Write the short text:** one sentence on what the skill is for and what it leaves out, the rules that hold all along, the special cases, and what the files leave unclear. No step-by-step in prose.
5. **Before sending,** check that every loop and fork the files describe is an arrow in the chart.
