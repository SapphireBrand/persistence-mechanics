# Persistence across scale · 3. The enzyme

**What persists?** An enzyme is a molecule with three distinct persistence criteria. Its **chain** persists while its amino acid sequence remains connected. Its **shape** persists while it retains or recovers its working fold within the interval we care about. Its **function** persists while it converts substrate to product at the required rate under specified conditions.

## The six pillars at three levels

| Pillar | Chain | Shape | Function |
|---|---|---|---|
| **Capacity** | Amino acid residues and their covalent backbone. | The intact chain and the interactions that support folding. | The folded enzyme and the residues that form its active site. |
| **Map** | Residue order embodies the sequence. | The fold embodies which residues sit near one another. | The active site’s geometry and chemistry embody which substrates it can act on. |
| **Protocol** | Reactants can reach exposed bonds. Cleavage fragments can leave. | Heat and exchanges with the surrounding solution can shift the conformations the chain occupies. | Substrate binds, undergoes a reaction, and leaves as product. |
| **Governor** | Backbone chemistry constrains the reactions that can sever the chain. | Interactions among residues favor some conformations over others. | The active site favors productive binding and particular reaction pathways. |
| **Toll** | Cleavage must cross an activation barrier. | Unfolding disrupts stabilizing interactions. | Each turnover has an activation barrier that catalysis lowers. Any co-reactant consumed by the reaction must be supplied at the interface. |
| **Margin** | Exposure to damaging conditions the chain can tolerate over the chosen interval. | How far conditions can shift while enough of the enzyme remains folded. | How far inputs or operating conditions can vary before output falls below the required rate. |

## One enzyme, three ways persistence can change

```mermaid
flowchart TD
    C["Chain · Connected amino acid sequence"]
    S["Shape · Working fold and active site"]
    F["Function · Product delivered at the required rate"]
    C -->|supports| S
    S -->|enables catalysis under suitable conditions| F
    D["Backbone cleavage<br/>Chain continuity is lost"] --> C
    H["Heat can unfold the enzyme<br/>The chain can remain intact"] --> S
    I["Substrate supply falls<br/>Chain and fold can remain intact"] --> F
```

This is **partitioned persistence**. The chain can outlast its working fold, and the fold can outlast an interruption in product output. The chain and fold are two levels of organization in the same molecule. Function is evaluated by what the folded molecule delivers at its boundary.

## The enzyme’s interface contract

```mermaid
flowchart LR
    I["Input interface<br/>Usable substrate and any required co-reactant<br/>Compatible temperature and solution conditions"]
    subgraph E["Enzyme boundary"]
        C["Intact chain"] --> S["Working fold"]
        S --> A["Active site · Binding and conversion"]
    end
    O["Output interface<br/>Expected product at or above the required rate"]
    I --> A --> O
```

The contract describes what must arrive, the conditions at the boundary, and what must leave. How the substrate is made and where the product goes are outside the enzyme’s description. If output falls, check whether the inputs meet the contract before attributing the failure to the enzyme itself.

**Try a prediction.** Heating stops product output, but the amino acid sequence is unchanged. What persisted? The chain persisted. If heating unfolded the active site, the working shape and catalytic function failed over that interval. If supplying substrate restores output without any change in fold, the interruption was at the input interface.
