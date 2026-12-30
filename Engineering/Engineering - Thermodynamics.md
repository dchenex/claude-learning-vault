---
tags: [explained, engineering, physics]
updated: 2026-12-30
summary: Specific and latent heat, the three laws of thermodynamics, why heat flows from hot to cold, the best efficiency an engine can have, and the heat transfer equations
written_by: ai
---
# Engineering - Thermodynamics

## Heat

**Heat** is energy that moves because of a temperature difference. Adding it to a material either warms it or changes its state:

| | What it is | Equation | Water |
|---|---|---|---|
| Specific heat, $c$ | Heat to warm 1 kg by 1 °C | $Q = mc\,\Delta T$ | 4.18 kJ/(kg·°C) |
| Latent heat of fusion, $L_f$ | Heat to melt 1 kg, with no temperature change | $Q = mL_f$ | 334 kJ/kg |
| Latent heat of vaporization, $L_v$ | Heat to boil 1 kg, with no temperature change | $Q = mL_v$ | 2,265 kJ/kg |

$Q$ is the heat, $m$ the mass and $\Delta T$ the temperature change. Freezing and condensing give the same latent heat back.

**Why the temperature stops rising:** in melting and boiling, the heat goes into pulling molecules apart instead of speeding them up. Boiling separates them completely, so it takes far more. Warming 1 kg of water from 0 to 100 °C takes 418 kJ, and boiling it away takes over 5 times that.

| Material | Specific heat, kJ/(kg·°C) |
|---|---|
| Water | 4.18 |
| Ice | 2.05 |
| Steam | 2.03 |
| Air | 1.01 |
| Aluminum | 0.90 |
| Concrete | 0.88 |
| Steel | 0.47 |
| Copper | 0.39 |

## Laws of thermodynamics

### 1st: energy is never made or lost

$$dU = \delta Q - \delta W$$

A system's internal energy $U$ rises with heat added, $Q$, and falls with work it does, $W$. $d$ is a small change in something the system has, $\delta$ a small amount passing in or out. Heat a gas with 100 J while it does 30 J of work on a piston, and $U$ rises 70 J.

### 2nd: entropy never falls in an isolated system

$$\Delta S \ge 0$$

Isolated means no heat, work or matter goes in or out. $\Delta S = 0$ is the ideal, lossless case. A freezer can lower the entropy of food because the food isn't isolated: the heat it releases raises the kitchen's entropy by more.

**What entropy is:** $S = k\ln\Omega$. $\Omega$ is how many microscopic arrangements look the same from outside, and $k = 1.38 \times 10^{-23}$ J/K is Boltzmann's constant. Spread-out energy has vastly more arrangements, so things drift that way by sheer odds.

**Why heat flows from hot to cold:** heat $Q$ moving at temperature $T$ (in kelvin) carries entropy $Q/T$. The same heat matters more to something cold: with little energy to begin with, its number of arrangements grows by a larger factor. When 100 J goes from 400 K to 300 K, the hot side loses $100/400 = 0.25$ J/K and the cold side gains $100/300 = 0.33$ J/K. The total rises, so it happens. The reverse would lower it.

**Why no engine can use all its heat:** 800 J from a source at 800 K brings 1 J/K of entropy, which can't vanish. Dumping it at 300 K takes 300 J of heat, so at most 500 J, or 62.5%, becomes work. In general, the best possible share is

$$\eta_\text{max} = 1 - \frac{T_\text{cold}}{T_\text{hot}}$$

[[Engineering - Engine Cycles]] shows how close real engines come.

### 3rd: entropy goes to zero at absolute zero

$$S \to 0 \text{ as } T \to 0$$

A perfect crystal at absolute zero (−273 °C) has only one arrangement, and $\ln 1 = 0$. You can approach that temperature but never reach it: each cooling step removes less than the last.

[[Statistics - Entropy]] links entropy to information.

## Heat transfer

$\dot{Q}$ is the heat moved per second, in watts, through or from an area $A$.

| Type | Equation | Symbols |
|---|---|---|
| Conduction | $\dot{Q} = \dfrac{kA(T_\text{hot} - T_\text{cold})}{L}$ | $k$: thermal conductivity, W/(m·K)<br>$L$: thickness |
| Convection | $\dot{Q} = hA(T_\text{surface} - T_\text{fluid})$ | $h$: heat transfer coefficient, W/(m²·K) |
| Radiation | $\dot{Q} = \varepsilon\sigma A(T_\text{surface}^4 - T_\text{surroundings}^4)$ | $\varepsilon$: emissivity, 0 to 1<br>$\sigma = 5.67 \times 10^{-8}$ W/(m²·K⁴)<br>$T$ in kelvin |
| Several in a row, such as wall layers | $\dot{Q} = \dfrac{T_\text{hot} - T_\text{cold}}{R_1 + R_2 + \dots}$ | $R$: thermal resistance, K/W<br>Conduction: $R = L/(kA)$<br>Convection: $R = 1/(hA)$ |

## Sources

- [The four laws of thermodynamics](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Supplemental_Modules_\(Physical_and_Theoretical_Chemistry\)/Thermodynamics/The_Four_Laws_of_Thermodynamics), LibreTexts
- [Classical thermodynamics](https://www.damtp.cam.ac.uk/user/tong/statphys/statmechhtml/S4.html), David Tong, Cambridge
- [Latent heat](https://en.wikipedia.org/wiki/Latent_heat) and [specific heat values](https://en.wikipedia.org/wiki/Table_of_specific_heat_capacities), Wikipedia
- [Thermal conduction](https://en.wikipedia.org/wiki/Thermal_conduction), [Newton's law of cooling](https://en.wikipedia.org/wiki/Newton%27s_law_of_cooling) and [Stefan–Boltzmann law](https://en.wikipedia.org/wiki/Stefan%E2%80%93Boltzmann_law), Wikipedia
