# Persistence across scale · 16. The solar system

**What persists?** Over a specified interval, the eight major planets remain distinct bodies in bound orbits around the Sun. Positions change continually, and the shapes and orientations of the orbits can change. The persistence criterion is that the planetary arrangement survives without a planet escaping or colliding with another body. The criterion and interval matter: this example makes no claim of indefinite stability. [NASA: Orbits and Kepler’s laws](https://science.nasa.gov/solar-system/orbits-and-keplers-laws/)

| Pillar | What it looks like at the orbital scale |
|---|---|
| **Capacity** | The Sun and planetary bodies supply the mass and the gravitational interactions that support the bound arrangement. |
| **Map** | The positions and velocities of the bodies embody the current orbital state. Together with their masses, they let us describe how the arrangement evolves. |
| **Protocol** | Gravitational coupling lets one body's motion affect another. Within the solar system, this coupling can redistribute orbital energy and angular momentum. |
| **Governor** | The laws of motion constrain how the arrangement evolves. In an isolated gravitational model, total energy and angular momentum are conserved. These constraints allow bound motion as well as escape under suitable conditions. |
| **Toll** | Changing a bound orbit requires an exchange of energy or angular momentum, depending on the change. In the idealized Sun–planet model, escape requires enough added orbital energy to reach the unbound threshold. An unchanged ideal orbit has zero recurring energy expenditure per revolution. |
| **Margin** | For a specified disturbance, there is room between the current state and a failure threshold. In the Sun–planet model, the gap to escape measures one such reserve. In the full solar system, collision and long-term orbital changes also matter. |

The pillar labels are a Persistence Mechanics interpretation. The simple escape example uses a two-body model to isolate one threshold.

## Interfaces and partitioned persistence

```mermaid
flowchart LR
    I["External influence · Gravity of a passing body"]
    subgraph S["Solar system boundary · Bound planetary arrangement"]
        A["Sun"]
        B["Planetary subsystem · Earth and Moon"]
        C["Other planets"]
        A <-->|Gravitational coupling| B
        A <-->|Gravitational coupling| C
        B <-->|Gravitational perturbations| C
    end
    O["Possible output in this model · An ejected body"]
    I -->|Perturbs orbital motion| B
    B -.->|If a disturbance ejects a planet| O
```

At the Earth–Moon boundary, the Sun and other planets enter the description through their gravitational influence. At the solar system boundary, those influences are internal interactions. A passing body outside that boundary can still alter the motion inside it through gravity. The diagram tracks orbital organization. Radiation belongs at the boundary when the question is the system's energy exchange, as in the [climate chapter](climate-persistence-system-thinking.md).

**Try a prediction.** Suppose a disturbance changes a planet's orbit but the planet remains bound and distinct. What persisted?

The previous orbit did not persist exactly. The planetary arrangement still meets the criterion we chose. If the planet escapes intact, the planet can persist as an individual while the original arrangement fails.

The series began with helium, where the nucleus could remain intact after the atom lost its neutrality. It ends with the same distinction at a larger scale: track the parts, the relationships that make them a whole, and the conditions under which those relationships endure.
