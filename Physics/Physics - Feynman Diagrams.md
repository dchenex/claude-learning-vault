---
tags: [physics]
updated: 2026-12-29
summary: How to read a Feynman diagram, the rules at each vertex, and what the picture stands for
written_by: ai
---
# Physics - Feynman Diagrams

See also [[Physics - Standard Model]], which covers the particles.

**A Feynman diagram shows particles meeting, swapping other particles and leaving.** This one is [[Chemistry - Nuclide Chart and Decay#Decay moves|beta decay]]: a down quark becomes an up by giving off a W, which turns into an electron and an antineutrino.

![[sm-beta-decay.png|500]]

Time runs left to right, and height means nothing. An arrow pointing back in time marks antimatter, which still moves forward.

![[sm-feynman-lines.png|600]]

**Every vertex, a point where lines meet, obeys the same rules:**

- Charge in equals charge out. Above, $-\frac13 = +\frac23 - 1$.
- Where matter meets, one arrow in and one arrow out, so the antineutrino and electron are a single line. Type changes only at a W.
- Bosons can also meet with no arrows at all, such as three gluons.

**Turn a vertex around and it is still allowed.** The one that makes an electron and an antineutrino can also turn a neutrino into an electron, which is one way neutrinos are detected.

**Lines that start and end inside the diagram are virtual:** never seen, and not bound to the particle's usual mass. That is how a neutron, only 0.0013 GeV heavier than a proton, can go through an 80 GeV W.

**A diagram is a term in a sum, not a path.** Each stands for a number. Add up every diagram with the same start and end, square the size of the total, and you get the chance of it happening. In electromagnetism, each extra pair of vertices brings in a factor of [[Physics - Constants#Universal|$\alpha$]], 1/137, so the simplest diagrams give nearly the whole answer.

## Sources

- [Feynman diagrams](https://www.hep.phy.cam.ac.uk/~lester/teaching/partIIIparticles/handouts2023/H3.pdf), Cambridge particle physics handout
