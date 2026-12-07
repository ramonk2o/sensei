# Flowchart

How a skill shows a flow, such as the steps of a skill, as a clickable chart. The template, `flowchart.html` beside this file, draws and places everything from the data the skill writes into it.

## Filling it

Copy `flowchart.html` and replace only the JSON inside `#flow-data`. Each step is `{"id", "who", "title", "what", "out", "fail", "next": [{"to", "label", "loop": true}]}`:
- `who` is `skill`, `script`, `agent` or `user`;
- `label` and `loop` only where they apply; a step without `next` flows to the one below, and an empty `next` ends the chart;
- list the steps so that every link that isn't a loop goes to a later one;
- `"changed": true`, only on a step the reader should see as changed, such as one a planned change adds or alters: the template draws a ring around it and adds a legend entry for the mark. A chart with no changed step has neither.

## Labels

The template's fixed texts are English. When the reader speaks another language, add a `labels` object to the JSON with these keys translated: `skill`, `script`, `agent`, `user`, `back`, `who`, `what`, `out`, `fail`, `goes`, `end`, `prev`, `next`, `hint`, `close`, `chart`, `badnext`, `unknown`, and `changed` when a step has it. Write `unknown`'s text wherever a step's field is unclear.

## Showing it

Show it with the session's inline visual tool when it has one. Otherwise put `<!doctype html><meta charset="utf-8"><meta name="color-scheme" content="light dark">` before it, save it as an HTML file outside the project (the session's scratch folder when it has one) and tell the user its path and that a browser opens it.
