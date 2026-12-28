---
tags: [reference-card, explained, chemistry, nuclear]
updated: 2026-12-28
summary: The map of all nuclei by protons and neutrons, why some are stable, and how each kind of decay moves a nucleus on it
written_by: ai
---
# Chemistry - Nuclide Chart and Decay

Explains part of my [[Chemistry]] card (card 2, front). See also [[Chemistry - Fusion and Fission]].

## Nuclide chart

A map of every known nucleus: protons up, neutrons across. A row is one element, and the nuclei along it are its isotopes, which differ only in neutrons. Solid squares are stable, and the outline encloses the known unstable ones.

**Notation.** In $^{238}_{92}\text{U}$ (U-238 for short), the bottom number is protons and the top is protons plus neutrons, the mass number. So it has $238 - 92 = 146$ neutrons.

**Why the stable line bends.** The strong force, which holds a nucleus together, reaches only neighbors, but protons repel each other across the whole nucleus. So big nuclei need extra neutrons, which add glue without repulsion.

**Magic numbers** (2, 8, 20, 28, 50, 82, 126) are counts of protons or neutrons that fill a shell, like the electrons in [[Chemistry - Periodic Table and Bonds]]. Such nuclei are harder to break. The card's straight lines mark the numbers from 20 up. Its circles mark four **doubly magic** nuclei, where both counts are magic:

| Nuclide | Protons | Neutrons |
|---|---|---|
| Ca-40 (calcium) | 20 | 20 |
| Ca-48 (calcium) | 20 | 28 |
| Sn-132 (tin) | 50 | 82 |
| Pb-208 (lead) | 82 | 126 |

Doubly magic does not guarantee stable. Sn-132 has far too many neutrons, and half of it is gone in 40 seconds. The other three effectively last forever.

## Decay moves

An unstable nucleus changes in steps until it is stable.

| Decay | Cause | Move | What happens |
|---|---|---|---|
| Beta − | Too many neutrons | Up 1, left 1 | $n \to p + e^- + \bar\nu$ |
| Beta + | Too many protons | Down 1, right 1 | $p \to n + e^+ + \nu$ |
| Alpha | Too heavy | Down 2, left 2 | 2 protons and 2 neutrons leave as a helium nucleus |
| Gamma | Too much energy | None | A high-energy photon, $\gamma$, leaves |

All but gamma change the number of protons, so they make a different element: cobalt-60 (27 protons) turns into nickel-60 (28) by beta −.

In beta decay, a neutron ($n$) turns into a proton ($p$), or the reverse. An electron ($e^-$) or its antimatter twin, the positron ($e^+$), carries off the charge difference. A neutrino ($\nu$) or antineutrino ($\bar\nu$) also leaves, a nearly massless particle that hardly touches anything.

### The uranium chain

Uranium-238 is too heavy and becomes lead-206 in 14 steps:

$$^{238}_{92}\text{U} \to {}^{206}_{82}\text{Pb} + 8\alpha + 6\beta^-$$

**Checking the count**

1. Only alphas change the mass number, by 4 each. It falls by $238 - 206 = 32$, so $32/4 = 8$ alphas.
2. Those alphas remove $8\times2 = 16$ protons.
3. The real drop is $92 - 82 = 10$, so betas must add back $16 - 10 = 6$, one each.

**Why it zigzags.** Alphas (long steps down-left) remove protons and neutrons equally, but lighter nuclei need a smaller share of neutrons. Betas (short steps up-left) correct the excess.

**Why it dates rocks.** Half the uranium decays in 4.5 billion years, its half-life. The later steps are far faster, so the first sets the clock. The more lead-206 the decay has added per uranium, the older the rock.

## Test yourself

Thorium-232 (90 protons) decays to lead-208 (82 protons). How many alphas and beta − decays?

**Answer:** Mass falls by 24, so 6 alphas. They remove 12 protons but the drop is only 8, so 4 betas.

## Sources

- [Magic number](https://en.wikipedia.org/wiki/Magic_number_(physics)), Wikipedia
- [Short-lived tin is doubly magic](https://physicsworld.com/a/short-lived-tin-is-doubly-magic/), Physics World
- [Decay of uranium-238](https://www.env.go.jp/en/chemi/rhm/basic-info/1st/01-02-08.html), Japan Ministry of the Environment
- [Decay chain](https://en.wikipedia.org/wiki/Decay_chain), Wikipedia
