# Persistence across scale · 8. The bean seedling

**What persists?** Follow one bean seedling after its first true leaves expand and begin exporting sugars. The seedling maintains viable tissues and continues growing as its cells divide and specialize. In [Spirogyra](spirogyra-persistence-system-thinking.md), broadly similar cells maintain a continuous filament. Here, specialized cells form tissues and organs with distinct jobs. Roots and leaves depend on exchanges that neither can supply alone.

## From specialized cell to whole plant

```mermaid
flowchart LR
    A["Root hair cell<br/>An epidermal cell with an extension<br/>that increases contact with the soil solution"]
    B["Root epidermis<br/>Tissue at the uptake boundary"]
    C["Root<br/>Multiple tissues absorb, regulate,<br/>and deliver water and minerals"]
    D["Bean seedling<br/>Roots, shoots, and vascular tissues<br/>maintain the growing individual"]
    A -->|part of| B -->|part of| C -->|part of| D
```

A root hair cell contributes surface area for uptake. The root as a whole must move water and dissolved minerals from its outer surface to the vascular interface. At the plant boundary, that delivery is an internal exchange. At the root boundary, it is an output requirement.

| Pillar | Root | Whole seedling |
|---|---|---|
| **Capacity** | Root hairs, living root tissues, and internal pathways for uptake and delivery. | Roots, leaves, stems, and vascular tissues. |
| **Map** | Local sensing of water and nutrient conditions and internal signals relevant to uptake and growth. | Distributed signals that reflect hydration and the balance between sugar supply and demand. |
| **Protocol** | Water and ions cross root tissues. Water and minerals enter xylem, and sugars arrive through phloem. | Exchange with the air and soil solution, plus transport among organs. |
| **Governor** | Selective transport and barriers regulate which solutes enter the vascular stream. | Regulation of stomata and growth adjusts water loss and resource demand. |
| **Toll** | Root maintenance, growth, and active ion uptake consume resources. | Maintenance, transport, and growth require materials, energy, and time. |
| **Margin** | Spare uptake capacity and stored carbohydrates can cushion temporary shortfalls. | Water and carbohydrate reserves and spare transport capacity help absorb interruptions. |

## The root–leaf exchange

```mermaid
flowchart LR
    I["Root input interface<br/>Water and dissolved minerals"]
    J["Leaf input interface<br/>Light and carbon dioxide"]
    O["Leaf output interface<br/>Water vapor and oxygen during net photosynthesis"]
    subgraph S["Individual bean seedling"]
        R["Roots<br/>Absorb water and minerals<br/>Require sugars for maintenance and growth"]
        V["Vascular transport<br/>Xylem delivers water and minerals<br/>Phloem delivers sugars"]
        L["Leaves<br/>Use light, carbon dioxide, and water<br/>Export sugars"]
        R -->|Water and minerals at xylem inlet| V
        V -->|Water and minerals delivered to leaves| L
        L -->|Sugars at phloem inlet| V
        V -->|Sugars delivered to roots| R
    end
    I --> R
    J --> L
    L --> O
```

The arrows show selected exchanges during this stage. The vascular subsystem also serves other growing tissues. Each interface has a requirement for what must arrive, where it must arrive, and at what rate. Leaf water supply can be assessed at the leaf interface. The method of uptake stays inside the root boundary.

### Six pillars of vascular transport

| Pillar | Implementation |
|---|---|
| **Capacity** | Functional xylem and phloem pathways within the transport boundary. |
| **Map** | The physical routing of the vascular network embodies which regions are connected. |
| **Protocol** | Water and minerals move through xylem. Sugars enter, move through, and leave phloem at the relevant interfaces. |
| **Governor** | Selective loading and unloading help regulate what enters or leaves the sugar transport pathway. |
| **Toll** | Maintaining transport tissues and actively loading or unloading solutes where required consumes energy and materials. |
| **Margin** | Headroom between actual transport demand and the amount the pathways can deliver under current conditions. |

This is **partitioned persistence**. Specialized cells form tissues, tissues form organs, and the seedling depends on those parts meeting one another’s interface requirements. Capacity is closed at each chosen boundary. An input from a neighboring subsystem belongs in the interface description.

**Try a prediction.** Water uptake and xylem delivery continue, but sugars stop reaching the roots. Can the seedling still look healthy?

It can for a time. Existing reserves can support root maintenance temporarily. If the interruption continues, root growth and maintenance can suffer, and water uptake may eventually decline. The first failed exchange is sugar delivery. The later shortfall appears at a different interface, when the roots can no longer supply enough water.
