---
tags: [explained, engineering, physics]
updated: 2026-12-30
summary: The Otto, Diesel, Brayton and Rankine cycles compared, with diagrams, ideal efficiency equations and what real engines reach
written_by: ai
---
# Engineering - Engine Cycles

Every heat engine repeats four steps: compress a fluid, heat it, let it expand and push something, then get rid of the leftover heat. Expanding hot fluid gives more work than compressing cold fluid costs, and the difference is the output.

![[engine-cycles.png]]

On the first three, the shaded area is the work from one cycle. Rankine is drawn with temperature and entropy because its fluid boils and condenses. Its dashed curve marks where water and steam exist together, and its shaded area is the heat turned into work.

## The four steps

| Cycle | 1 to 2 | 2 to 3 | 3 to 4 | 4 to 1 |
|---|---|---|---|---|
| Otto | Piston squeezes air and fuel | Spark burns it at constant volume | Hot gas pushes the piston | Exhaust is swapped for fresh air |
| Diesel | Piston squeezes air alone | Fuel sprayed in burns on contact, at constant pressure | Hot gas pushes the piston | Exhaust is swapped for fresh air |
| Brayton | Compressor squeezes air | Fuel burns at constant pressure | Hot gas spins a turbine | Exhaust leaves and fresh air enters |
| Rankine | Pump pressurizes water | Boiler turns it to steam at constant pressure | Steam spins a turbine | Condenser turns it back to water |

Steps 1 to 2 and 3 to 4 are ideally isentropic: no heat gets in or out and nothing is lost to friction, so entropy stays the same.

## Efficiency

| Cycle | Ideal efficiency | Example | Real engines |
|---|---|---|---|
| Otto | $1 - \dfrac{1}{r^{\gamma-1}}$ | $r = 10$: 60% | 20 to 40% in most cars |
| Diesel | $1 - \dfrac{1}{r^{\gamma-1}} \cdot \dfrac{r_c^{\gamma}-1}{\gamma(r_c-1)}$ | $r = 18$, $r_c = 2$: 63% | About 45% in trucks, 54% in the best ship engines |
| Brayton | $1 - \dfrac{1}{r_p^{(\gamma-1)/\gamma}}$ | $r_p = 15$: 54% | Up to about 46% in power plants |
| Rankine | $\dfrac{W_\text{turbine} - W_\text{pump}}{Q_\text{in}}$ | 480 °C steam at 80 times air pressure: 39% | 35 to 42% |

- $r$: compression ratio, the largest volume divided by the smallest
- $r_c$: cutoff ratio, the volume when burning ends divided by the volume when it starts
- $r_p$: pressure ratio, the pressure after the compressor divided by the pressure before
- $\gamma$: how strongly a gas heats up when squeezed, 1.4 for air

All of them stay below the limit set by the hottest and coldest temperatures in [[Engineering - Thermodynamics]].

## What holds each one back

- **Otto:** squeezing harder is more efficient, but too much makes the fuel ignite before the flame reaches it, called knock. That limits $r$ to about 10.
- **Diesel:** there is no fuel to ignite early, so $r$ can be 14 to 25. For the same $r$ it would be less efficient than Otto, and it wins by squeezing harder.
- **Brayton:** the turbine blades must survive the hot gas, and the compressor uses up much of the turbine's work.
- **Rankine:** pumping water takes only 1 to 3% of the turbine's work, but the steam is much cooler than burning gas, and the heat that boiled the water is mostly lost in the condenser.

## Combined cycle

**Use one engine's waste heat to run another.** A gas turbine's exhaust is still 450 to 650 °C, hot enough to boil water for a steam turbine. Together, the Brayton and Rankine cycles reach up to about 64%, the best of any large power plant that burns fuel.

## Sources

- Wikipedia: [Otto cycle](https://en.wikipedia.org/wiki/Otto_cycle), [Diesel cycle](https://en.wikipedia.org/wiki/Diesel_cycle), [Brayton cycle](https://en.wikipedia.org/wiki/Brayton_cycle), [Rankine cycle](https://en.wikipedia.org/wiki/Rankine_cycle), [combined cycle power plant](https://en.wikipedia.org/wiki/Combined_cycle_power_plant), [engine efficiency](https://en.wikipedia.org/wiki/Engine_efficiency)
