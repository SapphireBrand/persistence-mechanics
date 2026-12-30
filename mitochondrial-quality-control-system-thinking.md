# System Thinking · Mitochondrial quality control

**What persists?** A cell keeps supplying enough ATP to meet demand as individual mitochondria are maintained, removed, or replaced. Follow one cell over an interval long enough for some of that turnover to occur.

Selective removal of mitochondria is called **mitophagy**. In one experimentally studied route, Parkin accumulates on impaired mitochondria and promotes their removal through autophagy. This example uses that route to explain maintenance through turnover. [Original Parkin study](https://pubmed.ncbi.nlm.nih.gov/19029340/)

## The six pillars of selective removal

| Pillar | Implementation |
|---|---|
| **Capacity** | Cellular machinery that recognizes, encloses, and breaks down mitochondrial cargo. |
| **Map** | Molecular tags mark particular mitochondria as candidates for removal. |
| **Protocol** | Tagged cargo is enclosed and handed off to a lysosome for breakdown. |
| **Governor** | Damage-sensitive tagging and recognition constrain which mitochondria enter this removal route. |
| **Toll** | Tagging, enclosing, transporting, and degrading cargo take cellular resources and time. |
| **Margin** | Spare processing capacity lets the removal pathway handle a temporary increase in tagged cargo. At the cell boundary, spare ATP supply gives the cell room to take some machinery out of service. |

```mermaid
flowchart LR
    I["Input interface · Impaired mitochondrion"]
    subgraph Q["Quality control"]
        G["Governor · Selective tagging"]
        M["Map · Tags identify cargo"]
        P["Protocol · Enclose and hand off cargo"]
        C["Capacity · Enclosure and breakdown machinery"]
        T["Toll · Resources and time"]
        R["Margin · Spare processing capacity"]
        G --> M --> P
        C --> P
        R --> P
        P --> T
    end
    O["Output interface · Cargo broken down"]
    I --> G
    P --> O
```

## Two requirements at the cell boundary

```mermaid
flowchart TD
    S["ATP supply · Working mitochondria contribute to ATP production"]
    Q["Quality control · Removes selected impaired mitochondria"]
    N["Renewal · Maintains or rebuilds working capacity"]
    D["Cell work · Requires ATP at a sufficient rate"]
    S -->|Impaired mitochondria become removal candidates| Q
    Q -->|Selected mitochondria leave the working pool| S
    N -->|Working capacity maintained or rebuilt| S
    S -->|ATP delivered at the required rate| D
```

The cell has to keep meeting ATP demand during the turnover. The removal pathway can be described through what it receives and processes. ATP supply can be assessed at the delivery interface. Both requirements matter to the cell’s persistence.

**Try a prediction.** Does faster removal necessarily improve energy supply? If the remaining machinery can cover demand while capacity is rebuilt, turnover can proceed without a supply interruption. If removal reduces usable output faster than renewal can restore it, the cell can spend its ATP supply Margin and fall short of demand.

**Source and scope.** Kate Meyer’s *Three Biological Systems That Influence Aging and Longevity*, pp. 8–9, inspired the example. The Parkin study supports the selected removal mechanism. The six-pillar mapping and the comparison of removal, renewal, and demand are the Persistence Mechanics interpretation.
