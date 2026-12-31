---
tags: [explained, engineering, physics]
updated: 2026-12-30
summary: How parts and joints fail, in the order to check them, with the equation for each
written_by: ai
---
# Engineering - Failure Modes

For each mode, find the load that would cause it. The lowest one is how the part fails.

## From one load that's too big

![[failures-one-load.png]]

### Yielding and tensile overload

Yielding bends the part for good. Past the ultimate strength, it breaks. Find the stress from each kind of load:

| Load | Stress | Highest |
|---|---|---|
| Tension or compression | $\sigma = P/A$ | Everywhere on the section |
| Bending | $\sigma = My/I$ | At the top and bottom surfaces |
| Direct shear | $\tau = V/A$ | On average. The peak in a rectangular beam is 1.5 times this |
| Torsion | $\tau = Tr/J$, with $J = \pi d^4/32$ for a round bar | At the outer surface |

$P$ is the pull, $V$ the sideways force, $T$ the torque and $r$ the distance from the center. [[Engineering - Structures#Bending stress|Structures]] covers $M$, $y$ and $I$.

**Combined loads:** a shaft that is bent and twisted can yield when neither stress alone would do it. Add them as von Mises stress and compare that with yield:

$$\sigma_v = \sqrt{\sigma^2 + 3\tau^2}$$

**Sudden loads:** a load applied all at once, even with no drop, causes twice the stress of the same load applied slowly. A falling load causes more.

**Stress concentrations:** stress crowds around holes, notches and sharp inside corners. At a small round hole in a wide plate it is 3 times the average. For an oval hole of half-width $a$ across the load, with tip radius $\rho$:

$$K_t = 1 + 2\sqrt{a/\rho}$$

So a sharper corner is worse, and a fillet helps. In a ductile metal under one steady load, the hot spot yields and passes the load on, so this often matters little. In brittle materials and in fatigue, it matters fully.

### Buckling

A slender part in compression bows sideways, often far below yield. The load depends on stiffness, length and shape, not strength:

$$P = \frac{\pi^2EI}{(KL)^2}$$

A stronger alloy doesn't help. A shorter span, a wider section or fixed ends do. [[Engineering - Structures#Euler buckling|Structures]] has the values of $K$ and an example. Thin walls can also wrinkle locally before the whole part bows.

### Shear

Layers slide past each other, as in pins, bolts, keys and glue. Metals are weaker in shear than in tension:

| | Shear yield, of tensile yield | Shear ultimate, of tensile ultimate |
|---|---|---|
| Steel | 0.58 | 0.75 |
| Aluminum | 0.55 | 0.65 |

A pin held on both sides is in double shear: two surfaces share the load, so it carries twice as much.

### Too much deflection

Nothing breaks, but the part rubs, leaks or loses alignment. Stiffness decides it, so a stronger alloy doesn't help here either. For a beam fixed at one end, $\delta = PL^3/3EI$: length matters most, then section height.

### Brittle fracture

A crack runs through the part at once, at a stress that can be well below yield. It happens when the stress intensity $K$ reaches the material's fracture toughness $K_{Ic}$:

$$K = Y\sigma\sqrt{\pi a} \qquad a_\text{critical} = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2$$

$a$ is half the length of an internal crack, or the full depth of one at the surface. $Y$ depends on shape and is about 1.

| Material | $K_{Ic}$, MPa√m |
|---|---|
| Glass | 0.7–0.8 |
| Alumina, silicon carbide | 3–5 |
| 7075 aluminum | 20–35 |
| 4340 steel | 50 |
| Inconel 718 | 73–87 |
| Titanium alloys | 84–107 |

*Example:* 7075 at half its yield (234 MPa) with $K_{Ic} = 25$ breaks once an internal crack is about 0.29 in long.

## Joints

![[failures-joints.png]]

### Bolts

| Failure | Load it takes | What helps |
|---|---|---|
| Bolt tension | $\sigma A_t$, where $A_t$ is the area at the threads | Bigger or stronger bolt |
| Bolt shear | $\tau A$ for each surface cut | Keep threads out of the cut, or use double shear |
| Bearing | $\sigma_\text{bearing}\,d\,t$ | Thicker plate, bigger bolt |
| Tear-out | $2\,e\,t\,\tau$ | More distance to the edge |
| Net section | $\sigma(W - nd)\,t$ | Wider plate, fewer holes in a row |
| Thread stripping | $\tau$ times the threads' shear area | Deeper engagement, or a steel insert |

$d$ is the hole diameter, $t$ the plate thickness, $W$ its width, $n$ the holes in a row, and $e$ the distance from the hole's rim to the plate's edge. Bearing strength is about 1.5 times tensile strength.

*Example:* a 1/4-20 Grade 8 bolt through a 1/8 in thick, 1 in wide strip of 6061-T6. Loads that break each, in lbf:

| Hole center to edge | Bolt shear | Bearing | Tear-out | Net section |
|---|---|---|---|---|
| 1/2 in (2 diameters) | 2,900 | **1,800** | 2,300 | 3,600 |
| 1/4 in (1 diameter) | 2,900 | 1,800 | **800** | 3,600 |

So keep hole centers 1.5 to 2 diameters from the edge. Bearing is then the first to go, and it is the gentlest failure: the hole stretches and the joint still holds.

**Preload**, the clamping force from tightening, is what makes a bolted joint work. It is usually about 75% of the bolt's proof load, the most it can take without stretching for good.

- **It shields the bolt.** While the plates stay clamped, the bolt feels only about 10–20% of the outside pull, since the plates are stiffer.
- **It stops slip.** Friction between the plates carries the sideways load.
- **It is hard to set.** Only about 10% of the torque stretches the bolt. The rest fights friction, so a torque wrench can be off by 25% or more. $T = KdF$, with $K \approx 0.2$.
- **It gets lost.** Vibration, paint or soft surfaces settling, and heat all loosen a joint. Then the bolt takes the full load swing and fails by fatigue.

**Prying:** if a flange bends, its edge acts as a lever and the bolt feels more than the applied pull. A thicker flange, or bolts closer to the load, reduces it.

### Welds

- **Throat:** a fillet weld splits across its thinnest part, 0.707 times the leg. The usual design stress for steel is 0.30 times the electrode's strength. With E70 (70 ksi), a 1/4 in weld carries $0.707\times0.25\times21 = 3.7$ kip per inch.
- **Softened metal beside the weld:** the heat undoes aging. In one test, 6061-T6 fell from 40 ksi yield to about 15 ksi across the weld. Heat treat it again, thicken it there, or put the weld where stress is low.
- **Toe cracks:** fatigue starts at the weld's edge, where the shape changes sharply. Grinding it smooth helps.
- **Hydrogen cracking:** strong steels can crack a day or more after welding. Dry electrodes and preheating prevent it.
- **Lack of fusion and pores:** hidden from outside, so critical welds get X-ray or ultrasound.

### Adhesives

Glue is strong when the load spreads over the whole bond, and weak when it concentrates at one edge.

| Load | Where the stress goes |
|---|---|
| Shear, compression | Spread over the bond, so design for these |
| Cleavage | One edge, when stiff parts are pried apart |
| Peel | One thin line, when a flexible part is pulled back |

Even in a lap joint, stress peaks at the ends of the overlap, so doubling the length doesn't double the strength. Extra width does add up.

Look at the broken surfaces. Glue on both sides means the glue itself broke. One side bare means it never stuck, which points to surface preparation.

## Over time, or at lower loads

![[failures-over-time.png]]

### Fatigue

A repeated load grows a crack a little each cycle, until the rest breaks at once. The stress can be well below yield. In one set of case histories, fatigue caused 25% of failures in engineering parts and 55% in aircraft parts.

![[fatigue-curve.png]]

- **Steel** levels off near half its ultimate strength, up to a limit of about 42 ksi. Below that it lasts practically forever in clean, dry conditions.
- **Aluminum** never levels off, so it always has a limited life.
- **Real parts do worse** than these polished samples. Cracks start at the surface, so holes, scratches, welds, threads and corrosion pits all cut the life. Smooth surfaces, fillets and shot peening extend it.
- **A steady pull adds to the damage.** With swing $\sigma_a$, steady stress $\sigma_m$, fatigue strength $S_e$, ultimate strength $S_u$ and safety factor $n$:

$$\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_u} = \frac{1}{n}$$

### Resonance

Vibration at a part's natural frequency builds up until a small push makes a large swing, which then causes fatigue.

$$f = \frac{1}{2\pi}\sqrt{\frac{k}{m}} = \frac{1}{2\pi}\sqrt{\frac{g}{\delta}}$$

$k$ is stiffness, $m$ the mass it carries, and $\delta$ how far it sags under that mass's weight. A bracket that sags 0.01 in resonates near 31 Hz, or 1,900 rpm. Make it stiffer or lighter to move its frequency well above the source, or add damping.

### Corrosion

Even loss of thickness is easy to allow for. The dangerous kinds are local:

- **Pitting:** small deep holes that leak or start fatigue cracks. Salt does this to stainless steel and aluminum.
- **Crevice:** under washers, gaskets and laps, where trapped water has no fresh oxygen.
- **Galvanic:** two different metals touching in water. The more reactive one corrodes, and fastest when it is the smaller of the two. So stainless bolts in an aluminum plate are safer than aluminum bolts in a stainless plate. Insulate the two, and coat the nobler one.

### Creep

A hot part under steady load slowly stretches. In metals it becomes noticeable around 35% of the melting point in kelvin: about 680 °F for iron, but only 130 °F for pure aluminum. Plastics creep at room temperature, so a bolt clamping plastic loosens.

### Wear

Rubbing removes material. Hard surfaces, lubrication and lower contact pressure slow it.

## Specialty cases

These depend on the material and its surroundings, so a stress calculation alone won't show them.

| Failure | Most at risk | What happens | What helps |
|---|---|---|---|
| Hydrogen embrittlement | Steels harder than about HRC 32, 17-4 PH, titanium | Hydrogen from plating, welding or pickling gets into the metal, which then cracks under steady load | Bake after plating, or use a coating that adds no hydrogen |
| Stress corrosion cracking | 304L in warm salt water, 7075-T6, some titanium alloys | Steady tension and one particular chemical grow a crack | Change the alloy or temper, or remove tension or the chemical |
| Galling | Stainless on stainless, titanium, aluminum | Sliding surfaces weld together and seize, as in stainless threads | Anti-seize, different or harder metals, coatings, slower tightening |
| Fretting | Clamped joints that vibrate, press fits, splines | Tiny back-and-forth slips wear pits that start fatigue cracks | More clamping, a coating or lubricant |
| Cold brittleness | Carbon steel, 17-4 PH | Below some temperature it snaps with little stretch | Aluminum, 300-series stainless or nickel alloys, which stay tough |
| Thermal shock | Glass, many ceramics | Quick heating or cooling stresses the surface against the inside until it cracks | Low expansion, high conductivity, slower changes |

**How much stress corrosion takes away:** the toughness that resists a crack for a moment isn't the one that resists it for months.

| Alloy | In | Toughness, MPa√m | Below this, cracks don't grow |
|---|---|---|---|
| 18-8 stainless (like 304) | Magnesium chloride solution | 200 | 10 |
| Aluminum with zinc and magnesium (like 7075) | Salt solutions | 25 | 5 |
| Ti-6Al-1V | Potassium chloride solution | 60 | 20 |

**Thermal stress:** a part that can't expand gets stressed instead. Fully held, with expansion coefficient $\alpha$:

$$\sigma = E\alpha\,\Delta T$$

| Heated 100 °C (180 °F) | $\alpha$, 10⁻⁶/°C | Stress if fully held, ksi |
|---|---|---|
| Titanium | 8.6 | 14 |
| 6061 aluminum | 23.1 | 23 |
| Carbon steel | 10.8 | 31 |
| 304L stainless | 17.3 | 48 |

Length and thickness don't matter, so a bigger part doesn't help. Slots, flexures or matched materials do. Joints between different materials get this whenever the temperature changes: carbon fiber barely expands along its fibers, so aluminum bonded to it loads the glue in shear.

### Carbon fiber

![[failures-carbon-fiber.png]]

Fibers carry the load and the resin holds them in place, so most failures start in the resin or between layers.

| Failure | What happens | What helps |
|---|---|---|
| Fiber breakage | In tension, fibers snap with no yielding first | More layers along the load |
| Fiber kinking | In compression, the resin lets fibers tilt and buckle in a narrow band | Straight fibers, stiffer resin |
| Matrix cracking | Resin splits between fibers in layers that cross the load. Often harmless alone, but it starts delamination | Thin layers, mixed directions |
| Delamination | Layers separate at free edges, dropped layers and tight curves, where stress acts through the thickness | Drop layers gradually, wide radii, stitching |
| Open hole compression | Layers kink beside a hole. About half the plain strength is left with a 1/4 in hole | Thicker around holes |
| Compression after impact | An impact splits the layers inside, often with little to see, and they buckle separately. About 30–50% of the plain strength was left in one set of tests | Tougher resin, ultrasound inspection |
| Ramp tip | Where a sandwich panel's core tapers down to solid laminate, the skin turns a corner and is pulled off | Shallow ramp: in one test a 5° taper cost 7% of the strength, 30° up to 83% |
| Bolted joints | Bearing crushes the hole's edge, and countersunk heads pull through. No yielding evens out the load between bolts | Wide washers, more edge distance than metal, layers at ±45° |
| Hot and wet | Absorbed moisture softens the resin when hot, which hurts compression most | Test and design hot and wet |
| Corroding the aluminum it touches | Carbon conducts and is far less reactive than aluminum | Glass fiber layer between them, titanium fasteners |

## Safety factors

Safety factor is the load that causes failure divided by the expected load. It covers loads, materials and models that aren't known exactly.

| Use | Typical factor |
|---|---|
| Aircraft structure | 1.5 |
| Buildings | 2 |
| Cars | 3 |
| Pressure vessels | 3.5–4 |

Aircraft get away with a low one because weight costs so much that loads are studied, parts tested and structures inspected. Brittle materials, unknown loads and danger to people call for more.

## Sources

The pictures, the shapes of the fatigue curves, and all worked examples are my own. The bolt example uses 38 ksi for 6061 and 150 ksi for the bolt, a thread area of 0.0318 in², and shear at 0.65 and 0.6 of those. Advice with no source below is general engineering practice, including prying, weld toe grinding, fatigue with a steady pull, glue overlap length, which alloys suffer in the "Most at risk" column where Wikipedia doesn't name them, and most of the "What helps" column for carbon fiber. The ramp angles are from sandwich panels with a balsa core and glass skins. The thesis calls the spot the fillet tip, and "ramp tip" is taken to mean the same.

- Joints: [bolted joints](https://en.wikipedia.org/wiki/Bolted_joint), Wikipedia; [bolted joints](https://mechanicalc.com/reference/bolted-joint-analysis) and [lugs](https://mechanicalc.com/reference/lug-analysis), MechaniCalc; [plate failures](https://ocw.tudelft.nl/course-readings/7-2-6-main-takeaways-on-failure-of-mechanically-fastened-joints/), TU Delft; [edge distance](https://www.machinedesign.com/fasteners/what-s-difference-between-bearing-shear-and-tear-out-stress), Machine Design
- Welds: [fillet weld strength](https://blog.projectmaterials.com/quick-answers/materials/fillet-weld-strength-calculation/), Project Materials; [welded 6061](https://core.ac.uk/download/71297742.pdf), a 1965 test report on 3/4 in plate
- Adhesives: [stress types](https://3m.com/3M/en_US/bonding-and-assembly-us/resources/science-of-adhesion/common-stress-types-adhesive-joints), 3M
- Cracks: [fracture of cracked members](https://vtechworks.lib.vt.edu/bitstream/handle/10919/102306/Ch13_Fracture_Cracked_Members.pdf), Virginia Tech; [stress concentration](https://www.polyu.edu.hk/aae/AAEVirtualLab/modules/fatigue-crack-growth/stress-concentration.html), Hong Kong PolyU; [fracture toughness](https://en.wikipedia.org/wiki/Fracture_toughness), Wikipedia
- Carbon fiber: [failure types](https://ecm-academics.plymouth.ac.uk/jsummerscales/MATS347/MATS347A4%20fracture.htm), University of Plymouth; [compression failure](https://ntrs.nasa.gov/api/citations/19900016043/downloads/19900016043.pdf), [hole and impact strength](https://ntrs.nasa.gov/api/citations/19930003402/downloads/19930003402.pdf) and [hot and wet strength](https://ntrs.nasa.gov/api/citations/19880016096/downloads/19880016096.pdf), NASA; [ramps in sandwich panels](https://www.montana.edu/composites/documents/Russell%20Evertz%20Thesis.pdf), Montana State
- How often fatigue is the cause: [James, 2014](https://www.gruppofrattura.it/pdf/fig/numero30/309), table 1
- Wikipedia: [shear strength](https://en.wikipedia.org/wiki/Shear_strength), [fatigue](https://en.wikipedia.org/wiki/Fatigue_(material)), [creep](https://en.wikipedia.org/wiki/Creep_(deformation)), [galvanic corrosion](https://en.wikipedia.org/wiki/Galvanic_corrosion), [stress corrosion cracking](https://en.wikipedia.org/wiki/Stress_corrosion_cracking), [hydrogen embrittlement](https://en.wikipedia.org/wiki/Hydrogen_embrittlement), [galling](https://en.wikipedia.org/wiki/Galling), [fretting](https://en.wikipedia.org/wiki/Fretting), [ductility](https://en.wikipedia.org/wiki/Ductility), [delamination](https://en.wikipedia.org/wiki/Delamination), [thermal expansion](https://en.wikipedia.org/wiki/Thermal_expansion), [safety factors](https://en.wikipedia.org/wiki/Factor_of_safety)
