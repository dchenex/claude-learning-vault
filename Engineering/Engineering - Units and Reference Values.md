---
tags: [reference-card, explained, engineering, physics]
updated: 2026-12-28
summary: Unit conversions, the difference between lb, lbf and slug, and reference values for Earth and space
written_by: ai
---
# Engineering - Units and Reference Values

Explains part of my [[Engineering]] card (card 1, back).

**The trap:** lb is mass, lbf is force. On Earth, 1 lb weighs 1 lbf.

## Conversions

Multiply to go from left to right, divide to come back.

| Unit | Equals | What it is |
|---|---|---|
| in | 25.4 mm | Exact. The others are rounded. |
| ft | 0.305 m | 12 in |
| mi | 1.61 km | 5,280 ft |
| gal | 3.79 L | US gallon |
| lb | 0.454 kg | Mass |
| slug | 14.6 kg | Mass, 32.2 lb |
| lbf | 4.45 N | Force |
| ksi | 6.89 MPa | Stress: 1,000 lbf per square inch |
| lbf ft | 1.36 N m | Torque: 1 lbf on a 1 ft wrench |
| Btu | 1.06 kJ | Energy: warms 1 lb of water by 1 °F |
| cal | 4.18 J | Energy: warms 1 g of water by 1 °C. A food Calorie is 1,000 cal. |
| hp | 746 W | Power: lifts 550 lb by 1 ft every second |

A pascal (Pa) is 1 N/m², a joule (J) is 1 N pushing for 1 m, and a watt (W) is 1 J per second.

### Why the slug exists

$F = ma$ works in feet and seconds only if mass is in slugs:

$$1\ \text{lbf} = 1\ \text{slug}\times 1\ \text{ft/s}^2 \qquad 1\ \text{slug} = 32.2\ \text{lb}$$

The 32.2 is Earth's gravity in ft/s². In free fall, 1 lbf accelerates 1 lb at 32.2 ft/s², so it accelerates 32.2 lb (1 slug) at 1 ft/s².

*Example:* to accelerate 64.4 lb at 10 ft/s², the mass is $64.4/32.2 = 2$ slugs, so the force is $2 \times 10 = 20$ lbf.

## Earth and space

| Quantity | Value | What it means |
|---|---|---|
| Gravity | 9.81 m/s² | Speed a falling object gains each second, ignoring air. The same for any mass: twice the mass is pulled twice as hard, but is twice as hard to speed up. See [[Engineering - Physics Equations#Gravitation]]. |
| Pressure | $1.01\times10^5$ Pa | Weight of the air above you: on each square meter, as much as a 10,300 kg mass weighs ($101{,}000/9.81$) |
| Speed of sound | 340 m/s | In air at 15 °C. Molecules move faster in warmer air, so at 20 °C it is the 343 on the [[Music]] card. |
| Earth radius | $6.38\times10^6$ m | At the equator |
| Distance to Sun | $1.50\times10^{11}$ m | Average. Light takes 8.3 minutes. |
| Universe diameter | $8.80\times10^{26}$ m | 93 billion light years, for the part we can see. Light has had only 13.8 billion years to travel, but the space behind it kept stretching. See [[Astronomy - Distances and Expansion]]. |

## Test yourself

How heavy a load can a 2 hp winch lift at 1 ft per second, ignoring losses?

**Answer:** $2 \times 550 = 1{,}100$ lb

## Sources

- [Conversion factors](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8), NIST
