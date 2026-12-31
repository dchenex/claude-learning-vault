---
tags: [explained, engineering, physics]
updated: 2026-12-30
summary: What each heat property of a material means, with charts and values, the heat transfer equations, the ideal gas law and why squeezing a gas heats it, the three laws of thermodynamics, why heat flows from hot to cold, and the best efficiency an engine can have
written_by: ai
---
# Engineering - Thermodynamics

## Heat

**Heat** is energy that moves because of a temperature difference. When a material is heated, each of these properties controls one part of what happens:

![[heat-properties.png|650]]

| Property | Equation | Meaning |
|---|---|---|
| Specific heat, $c$ | $Q = mc\,\Delta T$ | Heat $Q$ to warm mass $m$ by $\Delta T$ |
| Latent heat, $L$ | $Q = mL$ | Heat to melt or boil mass $m$, with no temperature change |
| Conductivity, $k$ | See heat transfer below | How easily heat passes through |
| Diffusivity, $\alpha$ | $\alpha = \dfrac{k}{\rho c}$ | How fast warmth spreads, where $\rho$ is density |
| Expansion, $\alpha_L$ | $\Delta \ell = \alpha_L \ell\,\Delta T$ | How much a length $\ell$ grows |
| Emissivity, $\varepsilon$ | See heat transfer below | How well a surface radiates, from 0 to 1 |

### One material as it heats up

![[heating-curve.png|650]]

The slopes show specific heat, the flat parts show latent heat, and their heights are the melting and boiling points. While it melts or boils, the heat pulls molecules apart instead of speeding them up. Boiling separates them completely, so it takes over 5 times the heat of warming the water from 0 to 100 °C. Freezing and condensing give the same latent heat back.

### Materials compared

![[heat-materials.png|650]]

**The diagonals are $\rho c$,** the heat needed to warm a cubic meter by 1 °C. Solids and liquids all fall in a narrow band, so whatever conducts well usually warms through fast too. Air barely conducts, but there is so little of it to warm that it still changes temperature quickly.

**Time to warm through** is roughly $t \approx \ell^2/\alpha$ for a thickness $\ell$. For 10 cm of copper that is about 90 seconds, and for 10 cm of glass about 8 hours. Twice as thick takes four times as long.

| Material | Conducts $k$<br>W/(m·K) | Stores $c$<br>kJ/(kg·°C) | Warms $\alpha$<br>mm²/s | Expands $\alpha_L$<br>10⁻⁶/°C | Radiates $\varepsilon$<br>0 to 1 | Melts<br>°C | To melt $L$<br>kJ/kg |
|:--|--:|--:|--:|--:|--:|--:|--:|
| Copper | 401 | 0.39 | 111 | 17 | 0.04 | 1,085 | 209 |
| Aluminum | 237 | 0.90 | 97 | 23 | 0.04 | 660 | 397 |
| Carbon steel | 43 | 0.47 | 12 | 11 | 0.06 | 1,538 | 247 |
| Stainless steel | 16 | 0.50 | 4.2 | 17 | – | 1,400–1,450 | – |
| Concrete | 1.3 | 0.88 | 0.6 | 12 | 0.91 | – | – |
| Glass | 0.8 | 0.84 | 0.34 | 8.5 | 0.95 | – | – |
| Water | 0.6 | 4.18 | 0.14 | – | 0.96 | 0 | 334 |
| Pine | 0.1 | – | 0.08 | 3.5 | – | – | – |
| Air | 0.026 | 1.01 | 19 | – | – | – | – |

These are typical values near room temperature, with $\varepsilon$ for polished metal. Oxidized copper reaches 0.87 and aluminum 0.2. The last three carbon steel values are for iron, and pine's $\alpha_L$ is for fir along the grain. Glass softens gradually and pine burns, so neither melts. Other dashes are values left out. Alloys, concrete and wood vary a lot.

### Heat transfer

$\dot{Q}$ is the heat moved per second, in watts, through or from an area $A$.

| Type | Equation | Symbols |
|---|---|---|
| Conduction | $\dot{Q} = \dfrac{kA(T_\text{hot} - T_\text{cold})}{\ell}$ | $k$: thermal conductivity, W/(m·K)<br>$\ell$: thickness |
| Convection | $\dot{Q} = hA(T_\text{surface} - T_\text{fluid})$ | $h$: heat transfer coefficient, W/(m²·K) |
| Radiation | $\dot{Q} = \varepsilon\sigma A(T_\text{surface}^4 - T_\text{surroundings}^4)$ | $\varepsilon$: emissivity, 0 to 1<br>$\sigma = 5.67 \times 10^{-8}$ W/(m²·K⁴)<br>$T$ in kelvin |
| Several in a row, such as wall layers | $\dot{Q} = \dfrac{T_\text{hot} - T_\text{cold}}{R_\text{th,1} + R_\text{th,2} + \dots}$ | $R_\text{th}$: thermal resistance, K/W<br>Conduction: $R_\text{th} = \ell/(kA)$<br>Convection: $R_\text{th} = 1/(hA)$ |

## Gases

### Ideal gas law

$$pV = nRT$$

$p$ is pressure, $V$ volume, $n$ the amount in moles, $T$ temperature in kelvin, and $R = 8.314$ J/(mol·K). One mole is $6.02 \times 10^{23}$ molecules. With the volume fixed, doubling the kelvin temperature doubles the pressure.

**Why it works:** pressure is molecules hitting the walls, and temperature measures their average energy of motion, $\tfrac{3}{2}k_BT$ for each molecule, where $k_B = 1.38 \times 10^{-23}$ J/K is Boltzmann's constant. Hotter molecules hit harder and more often. A smaller volume means more hits.

**Where it fails:** it ignores the size of the molecules and the pull between them. Both matter at high pressure or near the point where the gas turns to liquid.

### Why squeezing a gas heats it

A moving piston hits molecules and they bounce off faster, like a ball off a swung bat. The work goes into the gas as energy. If no heat escapes, pressure rises more than the smaller volume alone would explain:

$$pV^\gamma = \text{constant} \qquad \frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{\gamma-1}$$

**Example:** squeeze air at 27 °C (300 K) to a tenth of its volume, as a gasoline engine does. It reaches $300 \times 10^{0.4} = 754$ K, or about 480 °C, and 25 times the pressure instead of 10. Letting it expand again cools it the same way.

**What $\gamma$ is:** the specific heat at constant pressure divided by the specific heat at constant volume, $c_p/c_v$. Heating a gas at constant pressure takes more, because it also expands and does work.

| Gas | $\gamma$ at 20 °C |
|---|---|
| Helium | 1.66 |
| Air | 1.40 |
| Steam | 1.33 |
| Carbon dioxide | 1.30 |

Molecules with more ways to spin and vibrate store energy there too, so they heat up less when squeezed.

## Laws of thermodynamics

### 1st: energy is never made or lost

$$dU = \delta Q - \delta W$$

A system's internal energy $U$ rises with heat added, $Q$, and falls with work it does, $W$. $d$ is a small change in something the system has, $\delta$ a small amount passing in or out. Heat a gas with 100 J while it does 30 J of work on a piston, and $U$ rises 70 J.

### 2nd: entropy never falls in an isolated system

$$\Delta S \ge 0$$

Isolated means no heat, work or matter goes in or out. $\Delta S = 0$ is the ideal, lossless case. A freezer can lower the entropy of food because the food isn't isolated: the heat it releases raises the kitchen's entropy by more.

**What entropy is:** $S = k_B\ln\Omega$. $\Omega$ is how many microscopic arrangements look the same from outside, and $k_B$ is Boltzmann's constant again. Spread-out energy has vastly more arrangements, so things drift that way by sheer odds.

**Why heat flows from hot to cold:** heat $Q$ moving at temperature $T$ (in kelvin) carries entropy $Q/T$. The same heat matters more to something cold: with little energy to begin with, its number of arrangements grows by a larger factor. When 100 J goes from 400 K to 300 K, the hot side loses $100/400 = 0.25$ J/K and the cold side gains $100/300 = 0.33$ J/K. The total rises, so it happens. The reverse would lower it.

**Why no engine can use all its heat:** 800 J from a source at 800 K brings 1 J/K of entropy, which can't vanish. Dumping it at 300 K takes 300 J of heat, so at most 500 J, or 62.5%, becomes work. In general, the best possible share is

$$\eta_\text{max} = 1 - \frac{T_\text{cold}}{T_\text{hot}}$$

[[Engineering - Engine Cycles]] shows how close real engines come.

### 3rd: entropy goes to zero at absolute zero

$$S \to 0 \text{ as } T \to 0$$

A perfect crystal at absolute zero (−273 °C) has only one arrangement, and $\ln 1 = 0$. You can approach that temperature but never reach it: each cooling step removes less than the last.

[[Statistics - Entropy]] links entropy to information.

## Sources

- [The four laws of thermodynamics](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Supplemental_Modules_\(Physical_and_Theoretical_Chemistry\)/Thermodynamics/The_Four_Laws_of_Thermodynamics), LibreTexts
- [Classical thermodynamics](https://www.damtp.cam.ac.uk/user/tong/statphys/statmechhtml/S4.html), David Tong, Cambridge
- Property values: [conductivity](https://en.wikipedia.org/wiki/List_of_thermal_conductivities), [specific heat](https://en.wikipedia.org/wiki/Table_of_specific_heat_capacities), [diffusivity](https://en.wikipedia.org/wiki/Thermal_diffusivity), [expansion](https://en.wikipedia.org/wiki/Thermal_expansion), [emissivity](https://en.wikipedia.org/wiki/Emissivity), [latent heat](https://en.wikipedia.org/wiki/Latent_heat), [copper](https://en.wikipedia.org/wiki/Copper), [aluminum](https://en.wikipedia.org/wiki/Aluminium), [iron](https://en.wikipedia.org/wiki/Iron) and [304 stainless steel](https://en.wikipedia.org/wiki/SAE_304_stainless_steel), Wikipedia. The diffusivity of concrete is worked out from its other values.
- [Thermal conduction](https://en.wikipedia.org/wiki/Thermal_conduction), [Newton's law of cooling](https://en.wikipedia.org/wiki/Newton%27s_law_of_cooling) and [Stefan–Boltzmann law](https://en.wikipedia.org/wiki/Stefan%E2%80%93Boltzmann_law), Wikipedia
- [Ideal gas law](https://en.wikipedia.org/wiki/Ideal_gas_law), [adiabatic process](https://en.wikipedia.org/wiki/Adiabatic_process) and [heat capacity ratio](https://en.wikipedia.org/wiki/Heat_capacity_ratio), Wikipedia
