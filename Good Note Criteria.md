---
tags: [writing, ai]
updated: 2026-12-28
summary: What a good note in this vault looks like, for anyone writing or scoring one.
written_by: ai
---
# Good Note Criteria

A good note is correct, and lets someone new to the topic understand it, use it and find it again quickly. Use this page to write a note or to score one. How to save, name and format notes is in [[AGENTS]].

## The criteria

Accuracy comes first: fix any error before judging the rest.

| Criterion | A good note | Warning sign |
|---|---|---|
| **Accuracy** (pass or fail) | Every fact matches its source and every calculation comes out right when redone | A number nobody can trace or reproduce |
| **Clarity** | Explains every number, symbol and step | A symbol or constant appears with no meaning given |
| **Understanding** | Says why, uses a concrete example, and lets readers test themselves | It states a rule, but not why it holds |
| **Findability** | Puts the main point first, and any fact can be found again in seconds | The answer is buried mid-paragraph |
| **Concision** | Has nothing that could be cut without losing meaning | Side trivia, or the same point made twice |
| **Split** | Covers one topic, divided from other notes where the content divides | Notes cut or merged to reach a set number or equal length |

Clarity and concision can seem to conflict. Cut asides and repetition, not the step a new reader needs.

## Which criteria fit which note

Accuracy, findability, concision and split apply to every note. The other two depend on its job:

| Type of note | Clarity and understanding |
|---|---|
| Explanation, like [[Statistics - Entropy]] | Both apply in full |
| Lookup list, like [[Acronyms]] or [[Vim Commands]] | Each entry should make sense alone. No reasons, examples or self-test needed |
| Cue card, like [[Astronomy]] | Bare on purpose: it should match the engraved card. Explanations belong in the topic's own folder |
| Record or summary, like [[Kyria - Layers]] or [[Craft of Writing Effectively]] | Clarity applies. Reasons only where they help; no self-test needed |
| Index, like [[Statistics - Overview]] | Say enough about each note to choose the right one |

## Explaining a formula

1. Say in words what it tells you.
2. Give the formula.
3. Define every symbol, with units, and say where any fixed number comes from.
4. Say why it has that shape: what makes the result grow or shrink?
5. Work an example.

*Weak:* "Gravity is $g = M/R^2$."

*Better*, shortened from [[Astronomy - Planets]]: "Gravity grows with mass, but on a wider planet you stand farther from the center. With mass $M$ and radius $R$ as multiples of Earth's, $g = M/R^2$. Mars has 0.107 Earth masses and 0.53 of Earth's radius, so $g = 0.107/0.53^2 = 0.38$ of Earth's gravity."

## Writing a worked example

- Use real numbers, from my own data or another note where possible.
- Show enough steps to redo it on a calculator.
- End with what the answer means, not just the number.
- If there is a common wrong answer, show why it fails.

## Writing a self-test

Ask about a case the note has not worked out, so it takes the idea and not just memory. Give the answer with its working, below the question or in a folded callout.

## Scoring a note

1. Decide its type, so it isn't marked down for something it doesn't need.
2. Check accuracy: open the sources and redo the calculations. List anything you couldn't check.
3. For each other criterion that applies, quote the weakest spot and suggest a fix. If nothing is wrong, say so. Judge split by looking at the whole folder.
4. Run the reader test: a new AI chat that has seen only the note answers questions about it. For an explanation, add a problem the note doesn't solve. Whatever it gets wrong or has to guess shows what the note is missing.

The scorer should not be the chat that wrote the note, because the writer already knows what it meant.
