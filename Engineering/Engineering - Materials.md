---
tags: [explained, engineering, physics]
updated: 2026-12-30
summary: What a stress-strain curve shows, the density, stiffness and strength of seven high-performance and six everyday materials, and how to choose between them
written_by: ai
---
# Engineering - Materials

**Stiffness is how little a part deforms. Strength is how much load it takes before damage.** Between alloys of the same metal, strength changes a lot and stiffness hardly at all. Stiffness comes from the bonds between atoms, which alloying usually changes little. Strength depends on how easily layers of atoms slide, which alloying and heat treatment do change. So a part that bends too far but springs back needs to be thicker, while one that stays bent needs a stronger alloy.

## Stress-strain curve

Stress is force divided by the area it acts on, in ksi (1,000 lbf per square inch). Strain is how much a part stretches as a share of its length. Pull a sample until it breaks and plot one against the other:

![[stress-strain.png]]

| On the curve        | Property                  | Meaning                                                                                                                       |
| ------------------- | ------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Slope at the start  | Stiffness, or modulus $E$ | How hard it is to stretch while it still springs back                                                                         |
| Where it bends over | Yield strength            | Where it starts to deform for good. With no sharp bend, it is taken at 0.2% permanent strain                                  |
| Highest point       | Ultimate strength         | The most stress it can take. For steel, about half the Brinell hardness, in ksi                                               |
| How far it runs     | Ductility                 | How much it stretches before breaking. Brittle materials like cast iron barely do, so they give no warning                    |
| Area underneath     | Toughness                 | Energy it absorbs before breaking, per unit volume. Mild steel takes over 3 times as much as 6061, at almost the same yield   |

## Materials

Metal strengths are the minimums to design with, so most parts are stronger. The rest are typical values. All are pulled unless the note says otherwise. A dash means no useful yield point.

| Material             | Density<br>lb/in³ | Stiffness<br>Msi | Yield<br>ksi | Ultimate<br>ksi | Note                                    |
| :------------------- | ----------------: | ---------------: | -----------: | --------------: | :-------------------------------------- |
| **High-performance** |                   |                  |              |                 |                                         |
| Al 6061-T6           |             0.098 |              9.9 |           35 |              42 |                                         |
| Al 7075-T6           |             0.101 |             10.3 |           68 |              78 |                                         |
| Ti-6Al-4V            |             0.160 |             16.0 |          120 |             130 |                                         |
| 304L, half hard      |             0.289 |             28.0 |          110 |             150 |                                         |
| 17-4 PH, H1025       |             0.282 |             28.5 |          145 |             155 |                                         |
| Inconel 718, aged    |             0.297 |             29.4 |          150 |             180 |                                         |
| CFRP quasi           |             0.057 |              8.4 |            – |             105 | Average, not a minimum. Snaps, no yield |
| **Everyday**         |                   |                  |              |                 |                                         |
| Mild steel, A36      |             0.283 |             29.0 |           36 |              58 |                                         |
| Gray cast iron       |             0.264 |            13–16 |            – |              30 | 109 ksi squashed                        |
| ABS plastic          |             0.038 |              0.3 |          6.2 |             6.2 | Softens with heat                       |
| Alumina, 99.5%       |             0.141 |             53.7 |            – |              44 | In bending. 377 ksi squashed            |
| Douglas fir          |             0.020 |              2.0 |            – |              12 | In bending, along the grain             |
| Concrete             |             0.084 |              2–6 |            – |         0.3–0.7 | 3–6 ksi squashed                        |

## Choosing for low weight

Divide stiffness or strength by density. Only the comparison matters, not the units.

- **Stiffness:** every high-performance metal and mild steel land near 100, like $9.9/0.098 = 101$ for 6061. So changing metal doesn't make a rod in tension stiffer for its weight. Carbon fiber, at 147, does. Alumina is far ahead at 381, but brittle.
- **Stiffness in bending:** a lighter material wins, because for the same weight it can be thicker, and bending stiffness grows with thickness cubed. That is why wood makes good beams and floors.
- **Strength:** by yield, titanium is the best metal here at 750, against 673 for 7075 and 357 for 6061. By ultimate strength, carbon fiber beats it easily, 1,842 to 813.

## Sources

- 6061, Ti-6Al-4V and Inconel 718: [sheet](https://kaspercalc.com/Chapter3.6(aluminum).html), [annealed plate](https://kaspercalc.com/Chapter5.4(titanium).html) and [bar](https://kaspercalc.com/Chapter6.3(heat-resistant).html) minimums from MIL-HDBK-5J, the free handbook that MMPDS replaced
- 7075 (thick extruded bar), 17-4 PH, 304L, mild steel, and cast iron density and strength: [MechaniCalc](https://mechanicalc.com/reference/material-properties-tables). The first three aren't checked against the handbook, whose [half-hard 304](https://kaspercalc.com/Chapter2.7(steel).html) is lower than the 304L here, at 92 yield and 141 ultimate.
- Carbon fiber: NCAMP [data](https://www.wichita.edu/industry_and_defense/NIAR/Documents/Qual-CAM-RP-2009-015-Rev-B-Hexcel-8552-IM7-MPDR-04.16.19.pdf) and [statistics](https://wichita.edu/industry_and_defense/NIAR/Documents/NCP-RP-2009-028-Rev-B-HEXCEL-8552-IM7-Uni-SAR-4-16-2019.pdf) for Hexcel IM7/8552, dry, at 70 °F, with no hole
- Other everyday materials: [cast iron](https://www.tubingchina.com/Mechanical-Properties-of-Gray-Cast-Iron.htm), Guanyu Tube; ABS [strength](https://en.wikipedia.org/wiki/Ultimate_tensile_strength), Wikipedia, [stiffness](https://www.curbellplastics.com/wp-content/uploads/2022/11/ABS-Data-Sheet.pdf), Curbell, and [density](https://www.onlinemetals.com/en/product-guide/alloy/abs), OnlineMetals; [alumina](https://www.coorstek.com/media/4235/advanced-alumina.pdf), CoorsTek; [Douglas fir](https://dendro.cnre.vt.edu/DENDROLOGY/woodtech/pseudotsuga_menziesii.pdf), Virginia Tech; [concrete](https://engineeringtoolbox.com/concrete-properties-d_1223.html), Engineering ToolBox
- Stress-strain chart: strengths from the sources above, curve shapes drawn by hand. Hardness rule: [Brinell](https://en.wikipedia.org/wiki/Brinell_scale), Wikipedia
