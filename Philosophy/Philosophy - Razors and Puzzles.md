---
tags: [reference-card, explained, philosophy]
updated: 2026-12-27
summary: Rules of thumb, thought experiments and the Fermi paradox
written_by: ai
---
# Philosophy - Razors and Puzzles

Explains my [[Philosophy]] card (card 3, back). See also [[Philosophy - Schools of Thought]].

## Razors

A razor shaves away weak explanations. It tells you where to look first. It is not proof.

| Razor | Example | Where it fails |
|---|---|---|
| **Occam:** prefer the explanation with fewer assumptions | Hoofbeats in Ohio: horses, not zebras | When the simple one fits the facts worse. See [[Statistics - Linear Regression#Overfitting|overfitting]]. |
| **Hanlon:** don't blame malice for what carelessness explains | They forgot to reply | When the "mistakes" always help one side |
| **Hitchens:** a claim made without evidence can be dismissed without evidence | "There's a ghost, prove me wrong." The proof is the claimer's job. | Dismissed is not disproved |
| **Hume's guillotine:** facts alone never give a "should" | "It's natural, so it's good" skips a step: why is natural good? | Facts still matter once you add a value |
| **Alder's laser sword:** if no experiment could settle it, don't debate it | "Do we all see the same red?" | It would rule out ethics, and itself |
| **Sagan:** extraordinary claims need extraordinary evidence | A miracle cure needs more than one story. [[Statistics - Bayes' Theorem]] shows why. | "Extraordinary" depends on what you already believe |
| **Grice:** people try to be helpful, so hear what they mean | "Can you pass the salt?" is a request | Contracts and code, where the exact words count |

## Thought experiments

**With an accepted answer**

- **Zeno's dichotomy.** To cross a room you must cover half, then half of the rest, forever. You still arrive, because infinitely many steps can have a finite total:

$$\tfrac12 + \tfrac14 + \tfrac18 + \dots = 1$$

- **Monty Hall.** Pick one of three doors. The host, who knows where the car is, opens another door with a goat. Switch? Yes. Your first pick is wrong 2 times in 3, and then the car is behind the other door. See [[Statistics - Monty Hall Problem]].
- **Hilbert's hotel.** Infinitely many rooms, all full. Move every guest up one room and room 1 is free. Infinity plus one is still the same infinity.
- **Twins.** One flies off near light speed and returns younger. Each sees the other's clock run slow, but only the traveler turned around, so the two aren't equivalent. See [[Physics and Math - Equations and Unit Circle]].
- **Olbers.** In an endless, ageless universe, every line of sight would end on a star. The night is dark mostly because the universe has a finite age, so most starlight hasn't reached us.

**Still debated, or no easy way out**

- **Ship of Theseus.** Replace every plank, one by one. Same ship? If the old planks are rebuilt, which is the original? Identity could lie in the material, the form or the history.
- **Sorites.** Remove one grain and a heap is still a heap. Repeat until one grain is left. Where did it stop? Many everyday words have no sharp edge, yet laws must draw one.
- **Liar.** "This sentence is false." If true, it's false. If false, it's true. Sentences about themselves can break logic, a trick reused in the halting problem in [[Computation - Logic and Limits]].
- **Prisoner's dilemma.** Two suspects, questioned apart. Years in prison, you / them:

| | They stay quiet | They betray |
|---|---|---|
| **You stay quiet** | 1 / 1 | 10 / 0 |
| **You betray** | 0 / 10 | 5 / 5 |

Whatever they do, betraying is better for you. Both reason this way and get 5 years instead of 1.

- **Schrödinger's cat.** Quantum rules leave an atom both decayed and not until measured. If it controls poison, is the cat both alive and dead? He meant this as a complaint: where does the quantum "both" stop?

**About time travel**

- **Grandfather.** Prevent your own birth, and who went back? A contradiction.
- **Bootstrap.** Take a book back to its author, who copies it. No contradiction, but nobody wrote it.

## Fermi paradox and the Drake equation

**The paradox.** The galaxy is over 10 billion years old, and ships at 1% of light speed could cross it in 10 million. So where is everybody?

**The equation** estimates $N$, the number of civilizations in our galaxy we could detect now:

$$N = R_* \times f_p \times n_e \times f_l \times f_i \times f_c \times L$$

| Symbol | Meaning | Known? |
|---|---|---|
| $R_*$ | New stars per year | Yes, a few |
| $f_p$ | Fraction with planets | Yes, near 1 |
| $n_e$ | Livable planets for each star with planets | Roughly, 0.1 to 1 |
| $f_l$ | Fraction of those where life starts | No |
| $f_i$ | Fraction of those that get intelligence | No |
| $f_c$ | Fraction of those that send signals | No |
| $L$ | Years they keep sending | No |

*Example:* take 2 new stars a year with 0.2 livable planets each. Give each unknown fraction 1 in 10, and let signals last 10,000 years.

$$N = 2 \times 1 \times 0.2 \times 0.1^3 \times 10{,}000 = 4$$

With 1 in 1,000 instead, $N$ is 0.000004 and we are alone. Both guesses are defensible, so the equation mainly shows what we don't know. See [[Statistics - Error Propagation]].

## Test yourself

1. "They ignored my email because they hate me." Which razor?
2. "People have always eaten meat, so it's fine." Which razor, and what is the missing step?

## Answers

1. Hanlon
2. Hume's guillotine. Missing: "what people have always done is fine".

## Sources

- [Alder's essay](https://philosophynow.org/issues/46/Newtons_Flaming_Laser_Sword)
- [Hanlon's razor](https://quoteinvestigator.com/2016/12/30/not-malice/)
- [Sorites paradox](https://plato.stanford.edu/entries/sorites-paradox/), Stanford Encyclopedia of Philosophy
