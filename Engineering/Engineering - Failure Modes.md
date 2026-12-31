---
tags: [explained, engineering, physics]
updated: 2026-12-30
summary: How parts and joints fail, in the order to check them, with the equation or cause and what helps
written_by: ai
---
# Engineering - Failure Modes

## From one load that's too big

![[failures-one-load.png]]

| Failure | Check | What helps |
|---|---|---|
| Yielding, then tensile overload | Tension $\sigma = P/A$, bending $\sigma = My/I$, torsion $\tau = Tr/J$ | More area or depth, stronger alloy |
| Buckling | $P = \pi^2EI/(KL)^2$ | Shorter span, wider section, fixed ends. Not a stronger alloy |
| Shear | $\tau = V/A$. Steel yields in shear at 0.58 of its tensile yield, aluminum at 0.55 | More area, or double shear, where two surfaces share the load |
| Too much deflection | $\delta = PL^3/3EI$ for a cantilever | Shorter, deeper section. Not a stronger alloy |
| Brittle fracture | $K = Y\sigma\sqrt{\pi a}$ reaches the toughness $K_{Ic}$ | Tougher material, smaller cracks |

$V$ is the sideways force, $T$ the torque, $r$ the distance from the center and $J = \pi d^4/32$ for a round bar. $a$ is half the length of an internal crack, and $Y$ is about 1. [[Engineering - Structures]] explains the rest.

**Bending and twisting together:** $\sigma_v = \sqrt{\sigma^2 + 3\tau^2}$, compared with yield.

**Stress concentrations:** $K_t = 1 + 2\sqrt{a/\rho}$ times the average, for a hole of half-width $a$ and tip radius $\rho$.

![[stress-concentration.png]]

## Joints

![[failures-joints.png]]

### Bolts and welds

| Failure | Load it takes | What helps |
|---|---|---|
| Bolt tension | $\sigma A_t$, where $A_t$ is the area at the threads | Bigger or stronger bolt |
| Bolt shear | $\tau A$ for each surface cut | Threads kept out of the cut, double shear |
| Bearing | $\sigma_\text{bearing}\,d\,t$, about 1.5 times tensile strength | Thicker plate, bigger bolt |
| Tear-out | $2\,e\,t\,\tau$ | Hole center 1.5 to 2 diameters from the edge |
| Net section | $\sigma(W - nd_h)\,t$ | Wider plate, fewer holes in a row |
| Thread stripping | $\tau$ times the threads' shear area | Deeper engagement, steel insert |
| Lost preload, so the bolt loosens | Clamping force $F = T/(Kd)$, with $K \approx 0.2$ | Tighten to about 75% of the bolt's proof load |
| Weld throat | $0.707\,h\,L\,\tau$, for leg $h$ and length $L$ | Bigger leg, longer weld |

$\sigma$ and $\tau$ here are the material's tensile and shear strength. $d$ is the bolt's nominal diameter, $d_h$ the hole diameter, $t$ the plate thickness, $W$ its width, $n$ the holes in a row, $e$ the distance from the hole's rim to the edge, $T$ the tightening torque, and $K$ the nut factor, which covers friction.

### Adhesives

| Failure | What helps |
|---|---|
| Peel or cleavage: all the load on one edge | Load it in shear or compression |
| Never stuck, so one side breaks away bare | Surface preparation |

## Over time, or at lower loads

![[failures-over-time.png]]

| Failure | Check | What helps |
|---|---|---|
| Fatigue | $\dfrac{\sigma_a}{S_e} + \dfrac{\sigma_m}{S_u} < 1$ | Lower stress, smooth surfaces, fillets |
| Resonance | $f = \dfrac{1}{2\pi}\sqrt{\dfrac{k}{m}}$ close to the source's frequency | Stiffer, lighter or damped |
| Creep | $T > 0.35\,T_\text{melt}$, in kelvin. Plastics creep at room temperature | Lower stress or temperature, nickel alloys |

$\sigma_a$ is half the gap between the lowest and highest stress, $\sigma_m$ the steady stress, $S_u$ the ultimate strength, $k$ the stiffness and $m$ the mass. $S_e$ is the fatigue strength, read from the curve for a polished sample. Real parts do worse:

![[fatigue-curve.png]]

## Specialty cases

| Failure | Most at risk | What happens | What helps |
|---|---|---|---|
| Hydrogen embrittlement | Steels harder than about HRC 32, 17-4 PH, titanium | Hydrogen from plating, welding or pickling makes it crack under steady load | Bake after plating, or a coating that adds no hydrogen |
| Stress corrosion cracking | 304L in warm salt water, 7075-T6, some titanium alloys | Steady tension and one particular chemical grow a crack | Change the alloy or temper, or remove either cause |
| Galling | Stainless on stainless, titanium, aluminum | Sliding surfaces weld together and seize, as in threads | Anti-seize, different or harder metals |
| Fretting | Clamped joints that vibrate, press fits | Tiny slips wear pits that start fatigue cracks | More clamping, coating, lubricant |
| Cold brittleness | Carbon steel, 17-4 PH | Snaps with little stretch when cold | Aluminum, 300-series stainless, nickel alloys |
| Thermal stress | Parts held at both ends, or bonded to a different material | Can't expand, so stress is $E\alpha_L\,\Delta T$ | Slots, flexures, matched expansion |
| Thermal shock | Glass, many ceramics | Fast heating or cooling cracks the surface | Low expansion, slower changes |

$\alpha_L$ is how much the material expands per degree, listed in [[Engineering - Thermodynamics#Materials compared]].

### Carbon fiber

![[failures-carbon-fiber.png]]

| Failure | Cause | What helps |
|---|---|---|
| Fiber breakage | Tension, with no yielding first | More layers along the load |
| Fiber kinking | Compression, when the resin lets fibers tilt | Straight fibers, stiffer resin |
| Matrix cracking | Load across the fibers. It starts delamination | Thin layers, mixed directions |
| Delamination | Stress through the thickness at edges, dropped layers and tight curves | Drop layers gradually, wide radii |
| Open hole compression | Layers kink beside a hole. About half the plain strength is left with a 1/4 in hole | Thicker around holes |
| Compression after impact | Hidden splits let layers buckle. About 30–50% of the plain strength was left in one set of tests | Tougher resin, ultrasound inspection |
| Ramp tip | The skin turns a corner where a sandwich core tapers out, and pulls off | Shallow ramp: in one test 5° cost 7% of the strength, 30° up to 83% |
| Bolted joints | Crushed hole edges, heads pulled through | Wide washers, more edge distance, ±45° layers |
| Hot and wet | Moisture softens the resin | Test and design hot and wet |
| Corroding aluminum it touches | Carbon conducts and is less reactive | Glass fiber layer between, titanium fasteners |

## Sources

The pictures and the shapes of the fatigue curves are my own. The fatigue check is the standard Goodman line. The "What helps" columns, and which alloys are most at risk where Wikipedia doesn't name them, are mostly general engineering practice without a source. The ramp angles are from sandwich panels with a balsa core and glass skins, and that source calls the ramp tip the fillet tip.

- Joints: [bolted joints](https://en.wikipedia.org/wiki/Bolted_joint), Wikipedia; [bolted joints](https://mechanicalc.com/reference/bolted-joint-analysis) and [lugs](https://mechanicalc.com/reference/lug-analysis), MechaniCalc; [plate failures](https://ocw.tudelft.nl/course-readings/7-2-6-main-takeaways-on-failure-of-mechanically-fastened-joints/), TU Delft; [edge distance](https://www.machinedesign.com/fasteners/what-s-difference-between-bearing-shear-and-tear-out-stress), Machine Design
- Welds: [fillet weld strength](https://blog.projectmaterials.com/quick-answers/materials/fillet-weld-strength-calculation/), Project Materials
- Adhesives: [stress types](https://3m.com/3M/en_US/bonding-and-assembly-us/resources/science-of-adhesion/common-stress-types-adhesive-joints), 3M
- Cracks: [fracture of cracked members](https://vtechworks.lib.vt.edu/bitstream/handle/10919/102306/Ch13_Fracture_Cracked_Members.pdf), Virginia Tech; [stress concentration](https://www.polyu.edu.hk/aae/AAEVirtualLab/modules/fatigue-crack-growth/stress-concentration.html), Hong Kong PolyU
- Carbon fiber: [failure types](https://ecm-academics.plymouth.ac.uk/jsummerscales/MATS347/MATS347A4%20fracture.htm), University of Plymouth; [compression failure](https://ntrs.nasa.gov/api/citations/19900016043/downloads/19900016043.pdf), [hole and impact strength](https://ntrs.nasa.gov/api/citations/19930003402/downloads/19930003402.pdf) and [hot and wet strength](https://ntrs.nasa.gov/api/citations/19880016096/downloads/19880016096.pdf), NASA; [ramps in sandwich panels](https://www.montana.edu/composites/documents/Russell%20Evertz%20Thesis.pdf), Montana State
- Wikipedia: [shear strength](https://en.wikipedia.org/wiki/Shear_strength), [fatigue](https://en.wikipedia.org/wiki/Fatigue_(material)), [creep](https://en.wikipedia.org/wiki/Creep_(deformation)), [stress corrosion cracking](https://en.wikipedia.org/wiki/Stress_corrosion_cracking), [hydrogen embrittlement](https://en.wikipedia.org/wiki/Hydrogen_embrittlement), [galling](https://en.wikipedia.org/wiki/Galling), [fretting](https://en.wikipedia.org/wiki/Fretting), [ductility](https://en.wikipedia.org/wiki/Ductility), [delamination](https://en.wikipedia.org/wiki/Delamination), [thermal expansion](https://en.wikipedia.org/wiki/Thermal_expansion)
