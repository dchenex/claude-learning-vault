---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-27
summary: What the material names and columns mean, and how to compare materials by weight.
written_by: ai
---
# Engineering - Materials

Explains this section of my card: [[Engineering#Materials (typical)|Materials (typical)]]. Part of [[Engineering - Overview]].

**What the columns mean**

- **ρ, density:** weight for a given size.
- **E, modulus:** stiffness. It barely changes with alloy or heat treatment. If an aluminum part bends too much, a stronger aluminum won't fix it.
- **Yield:** stress where metal starts to bend permanently.
- **Ultimate:** the highest stress before breaking. The gap between yield and ultimate is your warning.

**What the names mean**

| Material | Decoding | Typical reason to choose it |
|---|---|---|
| Al 6061-T6 | Magnesium and silicon alloy. T6 = heated, quenched, then aged. | Cheap, machines and welds well |
| Al 7075-T6 | Zinc alloy | Much stronger, but hard to weld and more prone to corrosion cracking |
| CFRP quasi | Carbon fibre with layers at 0°, ±45° and 90°, so it behaves about the same in every in-plane direction | Lightest. No yield value because it breaks without bending permanently first. |
| Ti-6Al-4V | 6% aluminum, 4% vanadium | Strong for its weight, handles heat and corrosion |
| 304L, half hard | Low-carbon stainless, strengthened by cold rolling | Corrosion resistance. Welding removes the added strength nearby. |
| 17-4 PH, H1025 | 17% chromium, 4% nickel, hardened by aging at 1025 °F | Strong stainless shafts and fittings |
| Inconel 718, aged | Nickel alloy | Keeps its strength when very hot, as in jet engines |

**Divide by density and a pattern appears.** Calculated from the card:

| Material | Stiffness ÷ density (10⁶ in) | Yield ÷ density (10³ in) |
|---|---|---|
| Al 6061-T6 | 101 | 357 |
| Al 7075-T6 | 102 | 673 |
| Ti-6Al-4V | 100 | 750 |
| 304L, half hard | 97 | 381 |
| 17-4 PH, H1025 | 101 | 514 |
| Inconel 718, aged | 99 | 505 |
| CFRP quasi | 147 | 1,842 (ultimate) |

Every metal here has almost the same stiffness for its weight. Swapping one for another won't make a simple tension part stiffer at the same weight. Carbon fibre will. In bending, a light metal still wins, because the same weight buys a thicker section.

**Before designing with these numbers:** the 6061 strengths are the published *minimum* limits, not averages. Typical 6061-T6 is nearer 39 yield and 45 ultimate. Minimums are the safer choice, but strength also depends on the product form and thickness, so use the data for your actual stock.

## Sources

- [Aluminum Association, mechanical property limits](https://www.aluminum.org/sites/default/files/2022-12/Table_11.1.pdf): 6061-T6 minimums of 35 and 38 ksi
- [6061 aluminium alloy](https://en.wikipedia.org/wiki/6061): typical against minimum strengths
