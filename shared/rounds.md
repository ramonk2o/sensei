# Rounds

How a skill asks the user for decisions: `meditate` while planning, `prepare` and `meditate` when settling the principles. The skill keeps its own list of what there is to settle; this file is the form of the asking.

## A round

The ready decisions, up to five, riskiest first, numbered. Each has a short title, the question with its options when it has any, and a line of its own that opens with the recommendation in bold, then its reason in one line:

```
1. **Sending.** Should the plugin send the emails, or only write them?
   - **Recommended: only write them.** Sending needs access to the user's mail account.
```

When a decision is the shape of an output (a round's format, a changelog entry), show each option as a short sample of that output, not a description.

Ask each question by what it changes in the user's work, not by the internal concept: "When you ask 'review this post', which skill should answer?", not "Border: copy or review?"

Ready decisions past five wait for the next round. The first round opens by saying how rounds work: each question has a recommendation and its reason, "ok" accepts them all, a number disagrees. End every round with one line: the user needs to answer only what they disagree with, and the case when the round asks for it.

## The reply

It accepts every recommendation it doesn't contest: "ok" accepts them all, "I disagree with 3" accepts the others. A question it mentions without deciding is asked again in the next round.
