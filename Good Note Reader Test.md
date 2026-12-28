---
tags: [writing, ai]
updated: 2026-12-28
summary: How to test a note with an independent AI agent that had no part in writing it.
written_by: ai
---
# Good Note Reader Test

To find what a note is missing, have an independent agent use it: a new AI chat that had no part in writing it. The writer can't do this test, because it already knows what it meant and reads past the gaps.

1. Give the agent only the note and the notes it links to.
2. Ask it questions the note should answer, plus one new problem on the topic. For [[Statistics - Entropy]], that could be the entropy of a coin that lands heads 75% of the time.
3. Whatever it gets wrong or has to guess shows what the note is missing.

Two things can mislead you:

- **It fills gaps from what it already knows.** Ask it to quote the line behind each answer, and to say when there isn't one.
- **It invents faults if pushed to find some.** Tell it that "no problems" is a fine answer.

What makes a note good is in [[Good Note Criteria]].
