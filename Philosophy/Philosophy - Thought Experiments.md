---
tags: [reference-card, explained, philosophy]
updated: 2026-12-28
summary: The card's twelve thought experiments, with the short answer to each and the reasoning behind it
written_by: ai
---
# Philosophy - Thought Experiments

Explains part of my [[Philosophy]] card (card 3, back).

## Thought experiments

**Ship of Theseus.** *Is it the same ship?* **Depends what you mean by same.** Replace every plank, one by one, then build a second ship from the old planks. By material, the second is the original. By unbroken history, the repaired one is.

**Sorites** (Greek for heaped). *When is it a heap?* **There is no sharp line.** Remove one grain and a heap is still a heap. Repeat until one grain is left. Where did it stop? Many words blur like this, such as "adult".

**Bootstrap.** *Who wrote it first?* **Nobody.** Take a book back in time to its author, who copies and publishes it. That is the book you took. No contradiction, but the book has no beginning.

**Zeno's dichotomy.** *Half, then half again…* **You still arrive.** To cross a room you must cover half, then half of the rest, forever. But infinitely many steps can have a finite total, and so can the times they take:

$$\tfrac12 + \tfrac14 + \tfrac18 + \dots = 1$$

Each step halves the gap left, so it shrinks below any size you name.

**Liar.** *This sentence is false.* **Neither true nor false works.** If it's true, it's false. If it's false, it's true. A program built to do the opposite of any prediction about itself sets the same trap, so no program can always predict whether another will stop. See [[Computation - Big O and Computing Limits]].

**Monty Hall.** *Switch or stay?* **Switch: it wins 2 times in 3.** One of three doors hides a car, the others goats. You pick one. The host, who knows where the car is, opens another door with a goat. Your first pick is wrong 2 times in 3, and then the car must be behind the last door. See [[Statistics - Monty Hall Problem]].

**Grandfather.** *Undo your birth?* **A contradiction.** Go back and stop your grandparents from meeting. Then you were never born, so who went back?

**Prisoner's dilemma.** *Betray or trust?* **Betraying pays, yet both lose by it.** Two suspects are questioned apart. Each cell gives the years in prison for you / them:

| | They stay quiet | They betray |
|---|---|---|
| **You stay quiet** | 1 / 1 | 10 / 0 |
| **You betray** | 0 / 10 | 5 / 5 |

Whatever they do, betraying is better for you: 0 instead of 1, or 5 instead of 10. Both reason like this and get 5 instead of 1. See [[Statistics - Expected Value]].

**Hilbert's hotel.** *Room for one more?* **Yes, even when full.** With infinitely many rooms, move the guest in room 1 to room 2, room 2 to 3, and so on. There is no last room, so everyone fits and room 1 is free.

**Twins.** *Which one is older?* **The one who stayed home.** The other flies off and returns. At 80% of light speed, 10 years at home is $10\sqrt{1 - 0.8^2} = 6$ years on the ship. In steady motion each sees the other's clock run slow, so neither view is special. But the traveler turns around, which switches them to a new steady motion halfway, while the one at home keeps a single view throughout. So it isn't a tie. See [[Physics and Math - Relativity]].

**Olbers.** *Why is night dark?* **The universe has a finite age.** If it were endless and ageless, every line of sight would end on a star, so the whole sky would glow. As it is, most starlight hasn't had time to reach us. The expansion of space also stretches light from far away, which dims it.

**Schrödinger's cat.** *Dead or alive?* **Still argued.** A cat is sealed in a box with an atom that may decay and release poison. Quantum rules leave the atom both decayed and not until it is measured. So is the cat both dead and alive? Contact with air and walls spreads the "both" among too many particles to detect, long before anyone looks. Why we see just one outcome is unsettled.

## Test yourself

In Monty Hall, the host opens a door at random and happens to show a goat. Does switching still win 2 times in 3?

**Answer:** no, it is 1 in 2. The 2 in 3 depends on the host knowing where the car is.

## Sources

- [Sorites paradox](https://plato.stanford.edu/entries/sorites-paradox/), [time travel](https://plato.stanford.edu/entries/time-travel/) and [decoherence](https://plato.stanford.edu/entries/qm-decoherence/), Stanford Encyclopedia of Philosophy
- [Olbers's paradox](https://en.wikipedia.org/wiki/Olbers%27s_paradox), Wikipedia
