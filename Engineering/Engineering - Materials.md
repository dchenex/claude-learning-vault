---
tags: [explained, engineering, physics]
updated: 2026-12-30
summary: What a stress-strain curve shows, the density, stiffness and strength of seven high-performance and six everyday materials, what their names mean, and how to choose between them
written_by: ai
---
# Engineering - Materials

**Stiffness is how little a part deforms. Strength is how much load it takes before damage.** Between alloys of the same metal, strength changes a lot and stiffness hardly at all. Stiffness comes from the bonds between atoms, which alloying usually changes little. Strength depends on how easily layers of atoms slide, which alloying and heat treatment do change. So a part that bends too far but springs back needs to be thicker, while one that stays bent needs a stronger alloy.

## Stress-strain curve

Stress is force divided by the area it acts on, in ksi (1,000 lbf per square inch). Strain is how much a part stretches as a share of its length. Pull a sample until it breaks and plot one against the other:

![[stress-strain.png]]

| On the curve | Property | Meaning |
|---|---|---|
| Slope at the start | Stiffness, or modulus $E$ | How hard it is to stretch while it still springs back |
| Where it bends over | Yield strength | Where it starts to deform for good |
| Highest point | Ultimate strength | The most stress it can take |
| How far it runs | Ductility | How much it stretches before breaking |
| Area underneath | Toughness | Energy it absorbs before breaking, per unit volume |

- **Strong isn't tough.** 6061 yields at almost the same stress as mild steel, but steel stretches much further and absorbs nearly 4 times the energy.
- **Brittle means no warning.** Cast iron breaks before it visibly bends. Ductile metals stretch first, then thin at one spot, called necking. [[Engineering - Failure Modes]] covers the other ways parts break.
- **0.2% yield:** most metals curve over with no sharp bend, so yield is set where a line with the same slope, starting at 0.2% strain, meets the curve.
- **Hardness** is resistance to being dented. It is quick to test and hardly marks the part, so it often stands in for strength. For steel, half the Brinell number is roughly the ultimate strength in ksi.

## High-performance materials

Typical values:

| Material | Density $\rho$, lb/in³ | $E$, Msi | Yield, ksi | Ultimate, ksi | Stiffness for weight, $E/\rho$ | Strength for weight, yield$/\rho$ |
|---|---|---|---|---|---|---|
| Al 6061-T6 | 0.098 | 9.9 | 35 | 38 | 101 | 357 |
| Al 7075-T6 | 0.101 | 10.3 | 68 | 78 | 102 | 673 |
| CFRP quasi | 0.057 | 8.4 | – | 105 | 147 | 1,842 (ultimate) |
| Ti-6Al-4V | 0.160 | 16.0 | 120 | 130 | 100 | 750 |
| 304L, half hard | 0.289 | 28.0 | 110 | 150 | 97 | 381 |
| 17-4 PH, H1025 | 0.282 | 28.5 | 145 | 155 | 101 | 514 |
| Inconel 718, aged | 0.297 | 29.4 | 150 | 180 | 99 | 505 |

- **$E$:** 1 Msi is 1,000 ksi, so at 9.9 ksi, 6061 stretches $9.9/9{,}900 = 0.1\%$.
- **Yield:** carbon fiber has none, because it snaps first

### What the names mean

**Aged**, or **precipitation hardened**, means held hot so tiny particles form in the metal. They block the sliding that lets it bend, so it gets stronger.

- **Al 6061-T6:** aluminum with magnesium and silicon. T6 means heated to dissolve those elements, cooled fast, then aged. Cheap, easy to machine and weld.
- **Al 7075-T6:** aluminum with zinc. Twice the yield of 6061, but hard to weld.
- **CFRP quasi:** carbon fiber reinforced polymer. Quasi-isotropic means layers at 0°, ±45° and 90°, so it is about equally stiff in every direction along the sheet.
- **Ti-6Al-4V:** titanium, 6% aluminum, 4% vanadium. Resists corrosion.
- **304L, half hard:** stainless steel. L is low carbon, so welds resist corrosion. Half hard means strengthened by cold rolling.
- **17-4 PH, H1025:** strong stainless steel, about 17% chromium and 4% nickel, precipitation hardened at 1025 °F.
- **Inconel 718, aged:** nickel alloy that stays strong when very hot.

## Everyday materials

Brittle ones and wood have no useful yield point, so this table compares pulling with squashing instead:

| Material | Density $\rho$, lb/in³ | $E$, Msi | Strength pulled, ksi | Strength squashed, ksi | Stiffness for weight | Strength for weight, pulled |
|---|---|---|---|---|---|---|
| Mild steel, A36 | 0.283 | 29 | 36 yield, 58 ultimate | 36 yield | 102 | 127 (yield) |
| Gray cast iron, class 30 | 0.264 | 13–16 | 30 | 109 | 49–61 | 114 |
| ABS plastic | 0.038 | 0.3 | 4–5 | – | 8 | 105–130 |
| Alumina, 99.5% | 0.141 | 54 | 44 (in bending) | 377 | 381 | 310 (in bending) |
| Douglas fir, dry, along the grain | 0.020 | 1.95 | 12 (in bending) | 7 | 99 | 630 (in bending) |
| Concrete | 0.084 | 2–6 | 0.3–0.7 | 3–6 | 24–71 | 4–8 |

- **Brittle materials are far stronger squashed than pulled,** because pulling opens tiny cracks and squashing closes them. Cast iron takes over 3 times as much, alumina and concrete around 9 times. So concrete gets steel bars wherever it is pulled.
- **Wood depends on direction.** Pulled across the grain, Douglas fir splits at about 0.34 ksi. Along the grain it is as stiff for its weight as steel.
- **Plastic is limited by stiffness.** ABS is about 100 times less stiff than steel, so plastic parts get ribs. It also softens with heat and slowly stretches under steady load.
- **Mild steel** is weak for its weight, but cheap, tough and easy to weld.

## Choosing for low weight

The two right-hand columns in the tables are stiffness and strength divided by density. Only the comparison matters, not the units.

- **Stiffness:** every high-performance metal and mild steel land near 100, so changing metal doesn't make a rod in tension stiffer for its weight. Carbon fiber, at 147, does. Alumina is far ahead at 381, but brittle.
- **Stiffness in bending:** a lighter material wins, because for the same weight it can be thicker, and bending stiffness grows with thickness cubed. That is why wood makes good beams and floors.
- **Strength:** titanium is the best metal here, and carbon fiber beats it easily. Comparing both by ultimate strength, it is 1,842 against 813.

## Sources

Stress-strain chart: yield, ultimate strength and stretch at break for steel and 6061, and the strength of cast iron (grade G3000), are from MechaniCalc below. ABS strength is from [Wikipedia](https://en.wikipedia.org/wiki/Ultimate_tensile_strength). The shapes between those points, and how far cast iron and ABS stretch, are typical and drawn by hand. Hardness rule: [Brinell](https://en.wikipedia.org/wiki/Brinell_scale), Wikipedia.

Density, stiffness and strength of the metals: [material properties](https://mechanicalc.com/reference/material-properties-tables), MechaniCalc. The carbon fiber values have no source yet.

Everyday materials: steel, and the density and strength of cast iron, are from MechaniCalc. The rest are from [cast iron](https://www.tubingchina.com/Mechanical-Properties-of-Gray-Cast-Iron.htm), Guanyu Tube; ABS [strength and stiffness](https://www.curbellplastics.com/wp-content/uploads/2022/11/ABS-Data-Sheet.pdf), Curbell, and [density](https://www.onlinemetals.com/en/product-guide/alloy/abs), OnlineMetals; [alumina](https://www.coorstek.com/media/4235/advanced-alumina.pdf), CoorsTek; Douglas fir [along](https://dendro.cnre.vt.edu/DENDROLOGY/woodtech/pseudotsuga_menziesii.pdf), Virginia Tech, and [across the grain](https://engineersedge.com/civil_engineering/wood_engineering_properties_2_13744.htm), Engineers Edge; [concrete](https://engineeringtoolbox.com/concrete-properties-d_1223.html), Engineering ToolBox. Bending strength stands in where no tension value was found, and it usually reads higher than tension.

Specification minimums, which the metal yields match: [6061 and 7075](https://www.aluminum.org/sites/default/files/2022-12/Table_11.1.pdf), [titanium](https://www.upmet.com/sites/default/files/products/datasheet/ti-6al-4v-datasheet.pdf), [304L](https://nks.com/coil/304-stainless-steel/), [17-4](https://www.ssa-corp.com/documents/Data%20Sheet%2017-4-Stainless-Steel-AMS-5643-UNSS17400.pdf), [718](https://www.ssa-corp.com/documents/Data%20Sheet%20718-Nickel-Inconel-718-AMS-5662-UNSN07718.pdf)
