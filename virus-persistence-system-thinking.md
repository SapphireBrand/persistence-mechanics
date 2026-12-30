# Persistence across scale · 5. The virus

**What persists?** DNA introduced the persistence of a sequence across copies. A virus adds another level: a lineage continues through a cycle in which the physical carrier can come apart and descendants take its place.

## Three things to track

```mermaid
flowchart LR
    P["Particle · Genome packaged in a protective structure"]
    G["Genome carried forward from the original particle"]
    D["Descendant particles · Newly assembled carriers"]
    L["Lineage · A continuing chain of descent"]
    P -->|original carrier comes apart| G
    G -->|inherited information passes to descendants| D
    D -->|descendants continue the cycle| L
```

- **Particle persistence** means an individual particle retains its packaged structure over the interval we care about.
- **Sequence persistence** means the particular sequence being tracked is still represented in at least one descendant.
- **Lineage persistence** means the chain of descent continues. Its genomes can change across generations.

An intact particle can remain after the last successful handoff. The reverse is also possible: the original particle can cease to exist as a package while its descendants carry the lineage forward.

## The six pillars of lineage persistence

| Pillar | What it looks like in the cycle |
|---|---|
| **Capacity** | The genome and the viral structures that package and carry it. At the particle boundary, the cell's internal machinery is outside this Capacity. |
| **Map** | The genome embodies inherited information carried from one generation to the next. |
| **Protocol** | The exchanges that connect the particle and cell-associated stages and make descendants available for the next handoff. |
| **Governor** | Physical and molecular constraints limit which transitions can proceed. |
| **Toll** | Copying and assembling descendants takes materials, energy, and time. |
| **Margin** | Multiple viable descendants give the lineage room to lose some carriers while another continues the cycle. |

## Interfaces and partitioned persistence

```mermaid
flowchart LR
    P["Incoming carrier · Packaged genome"]
    I["Input interface · A handoff to a compatible cell"]
    S["Cell-associated stage · Viral information passes into new carriers"]
    O["Output interface · Descendant particles become available for another handoff"]
    P --> I --> S --> O
    O -->|next generation| P
```

The **input interface** specifies the handoff that has to occur. The **output interface** specifies what the stage must deliver for another round to be possible. These exchanges describe the relevant environment at each boundary. The cell's internal implementation stays outside the particle's description.

This is **partitioned persistence**. The genome and its protective structure make up a particle. The lineage spans successive particles and the handoffs between them. Each boundary gives us a different way to ask what is still viable.

**Try a prediction.** New particles form inside a cell, but none become available for another handoff. What persisted?

Copies of the information and newly assembled particles can still exist. With the output interface interrupted, that branch cannot continue into another round through those particles.
