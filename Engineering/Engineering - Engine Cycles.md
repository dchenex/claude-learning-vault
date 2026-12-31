---
tags: [explained, engineering, physics]
updated: 2026-12-30
summary: How engine cycles work in general, the Carnot limit, the Otto, Diesel, Brayton and Rankine cycles compared, and heat pumps
written_by: ai
---
# Engineering - Engine Cycles

A cycle takes a fluid through a loop of steps and back to where it started. An engine takes in heat, turns some into work and gives off the rest. Run backwards, the same loop uses work to move heat from cold to hot.

## The steps cycles are built from

Ideal cycles are made of steps that each hold one thing constant:

| Held constant | Called | For a gas |
|---|---|---|
| Temperature $T$ | Isothermal | $pV$ stays the same. Heat goes in as fast as work comes out. |
| Entropy $S$ | Isentropic | $pV^\gamma$ stays the same. No heat in or out and no friction, so squeezing heats it and expanding cools it. |
| Pressure $p$ | Isobaric | Heating makes it expand |
| Volume $V$ | Isochoric | Heating only raises the pressure, with no work done |

$\gamma$ is how strongly a gas heats up when squeezed, 1.4 for air. On the two charts used for cycles, the steps look like this:

![[cycle-steps.png|650]]

**How to read a loop**

- **Area on the pressure-volume chart** is the work from one cycle.
- **Area on the temperature-entropy chart** is the heat turned into work, which is the same amount.
- **Clockwise** is an engine. **Counterclockwise** is a heat pump or refrigerator.

## Carnot cycle

**The most efficient cycle possible between two temperatures.** It takes in all its heat at the hottest temperature and gives it all off at the coldest:

![[carnot-cycle.png|650]]

1. **1 to 2:** squeeze with no heat flow, until it reaches $T_\text{hot}$
2. **2 to 3:** expand at $T_\text{hot}$ while heat $T_\text{hot}\,\Delta S$ flows in
3. **3 to 4:** expand with no heat flow, until it cools to $T_\text{cold}$
4. **4 to 1:** squeeze at $T_\text{cold}$ while heat $T_\text{cold}\,\Delta S$ flows out

The work is the difference between the two heats, the shaded rectangle. As a share of the heat taken in:

$$\eta_\text{Carnot} = \frac{(T_\text{hot} - T_\text{cold})\,\Delta S}{T_\text{hot}\,\Delta S} = 1 - \frac{T_\text{cold}}{T_\text{hot}}$$

Temperatures are in kelvin. [[Engineering - Thermodynamics]] shows why nothing can beat it.

**Why nobody builds one:** heat only flows quickly across a temperature difference. Taking in heat at exactly $T_\text{hot}$ would be endlessly slow, so a perfect Carnot engine would make almost no power. Real cycles accept lower efficiency to run fast.

## Real engine cycles

Each one swaps Carnot's constant-temperature steps for something a machine can do quickly:

| Cycle | Used in | Squeeze, 1 to 2 | Heat in, 2 to 3 | Expand, 3 to 4 | Heat out, 4 to 1 |
|---|---|---|---|---|---|
| Carnot | The ideal limit | Entropy | Temperature | Entropy | Temperature |
| Otto | Gasoline engines | Entropy | Volume | Entropy | Volume |
| Diesel | Diesel engines | Entropy | Pressure | Entropy | Volume |
| Brayton | Jet engines, gas turbines | Entropy | Pressure | Entropy | Pressure |
| Rankine | Steam power plants | Entropy | Pressure | Entropy | Pressure |

Each entry is what stays constant.

![[engine-cycles.png]]

Rankine is drawn with temperature and entropy because its fluid boils and condenses. Its dashed curve marks where water and steam exist together.

### What happens in the machine

| Cycle | 1 to 2 | 2 to 3 | 3 to 4 | 4 to 1 |
|---|---|---|---|---|
| Otto | Piston squeezes air and fuel | Spark burns it at constant volume | Hot gas pushes the piston | Exhaust is swapped for fresh air |
| Diesel | Piston squeezes air alone | Fuel sprayed in burns on contact, at constant pressure | Hot gas pushes the piston | Exhaust is swapped for fresh air |
| Brayton | Compressor squeezes air | Fuel burns at constant pressure | Hot gas spins a turbine | Exhaust leaves and fresh air enters |
| Rankine | Pump pressurizes water | Boiler turns it to steam at constant pressure | Steam spins a turbine | Condenser turns it back to water |

### Efficiency

| Cycle | Ideal efficiency | Example | Real engines |
|---|---|---|---|
| Otto | $1 - \dfrac{1}{r^{\gamma-1}}$ | $r = 10$: 60% | 20 to 40% in most cars |
| Diesel | $1 - \dfrac{1}{r^{\gamma-1}} \cdot \dfrac{r_c^{\gamma}-1}{\gamma(r_c-1)}$ | $r = 18$, $r_c = 2$: 63% | About 45% in trucks, 54% in the best ship engines |
| Brayton | $1 - \dfrac{1}{r_p^{(\gamma-1)/\gamma}}$ | $r_p = 15$: 54% | Up to about 46% in power plants |
| Rankine | $\dfrac{W_\text{turbine} - W_\text{pump}}{Q_\text{in}}$ | 480 °C steam at 80 times air pressure: 39% | 35 to 42%, the best with steam at 600 °C and 300 times air pressure |

- $r$: compression ratio, the largest volume divided by the smallest
- $r_c$: cutoff ratio, the volume when burning ends divided by the volume when it starts
- $r_p$: pressure ratio, the pressure after the compressor divided by the pressure before

All of them stay below Carnot for their hottest and coldest temperatures, because they take in some of their heat while the fluid is still cooler than its peak.

### What holds each one back

- **Otto:** squeezing harder is more efficient, but too much makes the fuel ignite before the flame reaches it, called knock. That limits $r$ to about 8 to 12 in most cars, though a few reach 14 or more.
- **Diesel:** there is no fuel to ignite early, so $r$ can be 14 to 25. For the same $r$ it would be less efficient than Otto, and it wins by squeezing harder.
- **Brayton:** the turbine blades must survive the hot gas, and the compressor uses up much of the turbine's work.
- **Rankine:** pumping water takes only 1 to 3% of the turbine's work, but the steam is much cooler than burning gas, and the heat that boiled the water is mostly lost in the condenser.

### Combined cycle

**Use one engine's waste heat to run another.** A gas turbine's exhaust is still 450 to 650 °C, hot enough to boil water for a steam turbine. Together, the Brayton and Rankine cycles reach up to about 64%, the best of any large power plant that burns fuel.

## Heat pumps and refrigerators

**An engine cycle run backwards.** Work goes in, and heat moves from cold to hot. A refrigerator, an air conditioner and a heat pump are the same machine. The only difference is which side you care about.

![[heat-pump.png|650]]

1. **Compressor:** squeezes the gas, so it becomes hotter than the hot side
2. **Condenser:** the gas gives off heat to the hot side and turns to liquid
3. **Expansion valve:** the pressure drops suddenly, and the liquid becomes colder than the cold side
4. **Evaporator:** the liquid takes in heat from the cold side and boils

The fluid, called a refrigerant, is chosen to boil at a low temperature. Boiling and condensing move a lot of heat because of latent heat.

**Coefficient of performance (COP)** is the heat moved divided by the work used. The Carnot limits are

$$\text{COP}_\text{heating} = \frac{T_\text{hot}}{T_\text{hot} - T_\text{cold}} \qquad \text{COP}_\text{cooling} = \frac{T_\text{cold}}{T_\text{hot} - T_\text{cold}}$$

- **It can be well above 1,** because the heat is moved, not made. A COP of 3 delivers 3 kWh of heat for 1 kWh of electricity. A plain electric heater has a COP of 1.
- **Example:** heating a room to 27 °C (300 K) from −3 °C (270 K) has a limit of $300/30 = 10$.
- **Real machines** reach about 2 to 5 in mild weather, and 1 to 4 below about −8 °C.
- **Small temperature gaps are cheapest,** so a heat pump works hardest on the coldest days, just when it is needed most. One that takes heat from the ground, which stays warmer in winter, does better.

## Sources

- Wikipedia: [Carnot cycle](https://en.wikipedia.org/wiki/Carnot_cycle), [thermodynamic cycle](https://en.wikipedia.org/wiki/Thermodynamic_cycle), [polytropic process](https://en.wikipedia.org/wiki/Polytropic_process), [Otto cycle](https://en.wikipedia.org/wiki/Otto_cycle), [compression ratio](https://en.wikipedia.org/wiki/Compression_ratio), [Diesel cycle](https://en.wikipedia.org/wiki/Diesel_cycle), [Brayton cycle](https://en.wikipedia.org/wiki/Brayton_cycle), [Rankine cycle](https://en.wikipedia.org/wiki/Rankine_cycle), [combined cycle power plant](https://en.wikipedia.org/wiki/Combined_cycle_power_plant), [engine efficiency](https://en.wikipedia.org/wiki/Engine_efficiency), [coefficient of performance](https://en.wikipedia.org/wiki/Coefficient_of_performance), [heat pump](https://en.wikipedia.org/wiki/Heat_pump), [vapor-compression refrigeration](https://en.wikipedia.org/wiki/Vapor-compression_refrigeration)
