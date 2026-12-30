# Persistence across scale · 7. The Spirogyra filament

**What persists?** Follow one individual *Spirogyra* filament during vegetative growth. It remains a continuous, unbranched chain of living cells as cells divide and the chain lengthens. The filament is the whole at this scale. Its individual cells are the subsystems. During the stage considered here, those cells are broadly similar and photosynthetic. [Study of Spirogyra development](https://pmc.ncbi.nlm.nih.gov/articles/PMC13519894/) · [Study of cell division in Spirogyra](https://pubmed.ncbi.nlm.nih.gov/27096344/)

## The six pillars of the filament

```mermaid
flowchart TD
    subgraph F["Individual filament boundary"]
        C["CAPACITY · Living cells and their walls<br/>Support photosynthesis, maintenance, and growth"]
        M["MAP · Physical arrangement of cells<br/>The chain embodies which cells are neighbors"]
        P["PROTOCOL · Exchanges at exposed surfaces and cell junctions<br/>Cells take up materials at exposed surfaces.<br/>A cross-wall forms between daughter cells."]
        G["GOVERNOR · Orientation of division<br/>Division across the filament adds daughter cells in line"]
        T["TOLL · Energy, materials, and time<br/>Maintaining cells and building new cells and walls takes resources"]
        R["MARGIN · Tolerance of disturbance at the junctions<br/>Neighboring cells can remain joined through some mechanical strain"]
        C -->|provides the cells that form| M
        G -->|constrains where the new wall forms| P
        P -->|adds cells within the chain| M
        P -->|growth uses resources| T
        R -->|helps preserve continuity| M
    end
```

The pillar labels are a Persistence Mechanics interpretation of the vegetative filament. Its **Map** is embodied in its structure. Its **Governor** is the physical organization of division that preserves the single-file form as cells are added.

## Cells as subsystems

```mermaid
flowchart LR
    I["Filament inputs<br/>Light, dissolved inorganic carbon, and mineral nutrients"]
    O["Filament output<br/>Oxygen during net photosynthesis"]
    subgraph F["Individual filament boundary"]
        direction LR
        A["Cell A · Subsystem<br/>Its own Capacity, Map, Protocol,<br/>Governor, Toll, and Margin"]
        B["Cell B · Subsystem<br/>Its own Capacity, Map, Protocol,<br/>Governor, Toll, and Margin"]
        C["Cell C · Subsystem<br/>Its own Capacity, Map, Protocol,<br/>Governor, Toll, and Margin"]
        A ---|shared cross-wall · mechanical connection| B
        B ---|shared cross-wall · mechanical connection| C
    end
    I --> F
    F --> O
```

At the **cell boundary**, the exposed surface admits exchanges with the water and receives light. At a junction, the interface requirement we are tracking is mechanical: adjoining cells must remain connected. We can specify what each cell receives at its exposed surfaces, what it releases, and what connection it must maintain without describing the machinery inside its neighbors. Each cell’s Capacity is inside its own boundary.

This is **partitioned persistence**: the individual filament consists of persistent cells connected through interfaces. The cells supply the living parts, and their junctions make those parts one continuous filament. The filament can retain that organization as the number of cells changes.

**Try a prediction.** Cell B divides and both daughter cells remain in the chain. What changes, and what persists?

The cell count increases and the local neighbor relationships change. The individual filament persists as one continuous, unbranched chain. The bean seedling will add a new feature: specialized tissues and organs whose distinct outputs support one another.
