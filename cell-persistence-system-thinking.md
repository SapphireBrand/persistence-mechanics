# Persistence across scale · 6. The single cell

**What persists?** An animal cell maintains a viable internal environment even as it spends ATP, replaces proteins, and exchanges materials across its membrane. This chapter follows three contributing subsystems over an interval in which the cell stays alive without dividing.

## Partitioned persistence

Each subsystem has its own boundary, its own six pillars, and a job we can assess by examining what crosses that boundary. **Capacity** is closed at the chosen boundary: only the resources and mechanisms inside it count as its Capacity. Required inputs from outside are part of the interface description.

Here, **independence** means we can specify a subsystem using its input and output requirements. For example, membrane transport requires usable ATP at a sufficient rate. It can be described without specifying how the ATP is made. Its **Map** reflects the interface conditions relevant to transport. The ATP supply subsystem has its own Capacity and its own persistence requirements.

```mermaid
flowchart LR
    I["Cell input interfaces<br/>Usable nutrients and oxygen"]
    O["Cell output interfaces<br/>Waste products and heat"]
    subgraph CELL["Cell boundary · A viable internal environment persists"]
        subgraph A["ATP supply"]
            E["Replenish ATP as it is used<br/>Capacity · Map · Protocol<br/>Governor · Toll · Margin"]
        end
        subgraph B["Protein renewal"]
            R["Replace worn proteins<br/>Capacity · Map · Protocol<br/>Governor · Toll · Margin"]
        end
        subgraph C["Membrane transport"]
            M["Maintain usable ion gradients<br/>Capacity · Map · Protocol<br/>Governor · Toll · Margin"]
        end
        E -->|ATP at the required rate| R
        E -->|ATP at the required rate| M
        R -->|Usable replacement transport proteins| M
        M -->|Internal ion conditions within range| E
        M -->|Internal ion conditions within range| R
    end
    I -->|Material inputs at the boundary| CELL
    CELL -->|Material and heat outputs at the boundary| O
```

The arrows show selected dependencies. The cell has other subsystems and exchanges. Each arrow represents a requirement on what is delivered, where, and at what rate or within what range. At the cell boundary, the ATP exchange is internal. At the transport boundary, ATP availability is an environmental condition specified at the interface.

## The six pillars recur inside each boundary

| Pillar | ATP supply | Protein renewal | Membrane transport |
|---|---|---|---|
| **Capacity** | Machinery that replenishes ATP | Machinery that builds and replaces proteins | Membrane and working transport proteins |
| **Map** | Molecular state reflects ATP availability and demand | Instructions embody which proteins to make | Ion gradients embody the distinctions maintained across the membrane |
| **Protocol** | ATP delivery and return of spent forms such as ADP | Reading instructions and handing off usable proteins | Selective movement of ions across the membrane |
| **Governor** | Regulation adjusts ATP production as demand changes | Regulation adjusts which proteins are made and how much is made | Gating and pump activity constrain ion movement |
| **Toll** | Replenishment uses chemical resources and takes time | Building and replacing proteins takes materials, energy, and time | Active pumping consumes ATP |
| **Margin** | Spare ATP production rate above ordinary demand | Spare renewal capacity to replace additional losses | Spare pumping capacity above the ordinary ion leak |

The whole is composed of its constituents **with their interfaces connected**. To account for the cell’s persistence, trace what each part delivers and whether that meets the requirements of the receiving part. The partitions also let you change the implementation behind an interface while retaining the same description of the subsystem that depends on it, provided the exchange still meets its requirements.

**Try a prediction.** The cell can still make ATP and its membrane pumps are intact, but usable ATP at the pumps falls below what they need. What persists?

The ATP production machinery and the pump proteins may remain intact. The required exchange has failed. Active transport can fall short, and the ion gradient can decay. To find the failure, check **what the supplying subsystem delivers at the receiving boundary**, as well as whether each subsystem is still intact.
