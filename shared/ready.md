# Ready

A change, from a backlog entry or from a request with no entry, is ready when its change plan can be written without asking the maintainer for a decision and it fits one pull request; anything else **needs clarification**. This file is the only place that says what counts as a case and when a reason stands in for one. For an entry (its fields are in `backlog.md`, An entry), ready means it has:
- **The case:** real or hypothetical, in Motivation, or the maintainer's explicit decision to go without one, in Decisions. A real case is what a skill was asked, what it did and what it should have done, shown by the conversation or an excerpt; a review finding that names the text and the realistic request it breaks, or a cut that names the text and the test it fails, is one too. A hypothetical case quotes at least one request as the user typed or would type it (the maintainer may reconstruct it; a narration of what was asked isn't one), marked "(hypothetical)". An account with no request isn't a case yet: ask "what was typed, or what would you type?" without proposing a request, since an invented one tests only what the model already expects. "No case recorded" alone isn't a case. Ask for the case at most once: when the maintainer says there is none, record that in Decisions as their decision to go without one, and don't ask again. Two kinds of change need no case, only their reason, in the maintainer's words, in Motivation:
  - one that doesn't alter how a skill answers a request (a rename, moved files, a wording fix, a cleanup that keeps every answer); the part of it that touches a description or a skill's behavior needs the case for that part;
  - one made for the plugin's structure, even when it alters how a skill answers, all of it on that reason: a skill that knows another's internals, a rule repeated across skills, disorder that will weigh on later changes. The reason tells it: one that names the structure is enough; one that names a task ("the post came out with the wrong margin") asks for the case.

  When the reason isn't given, ask for it once, in one sentence, without asking for a case or a request. An impression about how a skill answers ("it's off") isn't a reason: it asks for the case.
- **The expected behavior:** what the skill should do after the change, in Description.
- **Acceptance criteria**, in their field.
- **No open questions.**

An entry that lacks any of these needs clarification. Set an entry's readiness by this test each time it's written or changed, and when it needs clarification, tell the maintainer what it lacks.
