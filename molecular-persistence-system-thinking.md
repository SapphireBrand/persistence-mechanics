# Persistence across scale · 2. The water molecule

**What persists?** Follow one H₂O molecule as water evaporates. It leaves the liquid with both hydrogen atoms still bonded to the same oxygen atom. Now consider a different event: the molecule absorbs a photon and dissociates into OH and H. Its nuclei survive, while its organization as H₂O is lost.

## The six pillars

```mermaid
flowchart TD
    C["CAPACITY · Hydrogen and oxygen nuclei and electrons<br/>Support bound molecular states"]
    M["MAP · The bonding arrangement<br/>Two hydrogens bonded to one oxygen<br/>embody the molecular identity"]
    P["PROTOCOL · Collisions and coupling to light<br/>Provide channels for exchanging energy"]
    G["GOVERNOR · Conservation laws and quantum transition rules<br/>Constrain which changes those exchanges can produce"]
    T["TOLL · Energy required to break an O–H bond<br/>and separate the molecule into OH and H"]
    R["MARGIN · Energy gap from the current state<br/>to the OH + H dissociation threshold"]

    C -->|supports| M
    P -->|provides routes for energy transfer| T
    G -->|constrains possible transitions| P
    R ---|same threshold viewed from the starting state| T
```

For this reaction, **Toll** is the energy required to separate the fragments. **Margin** is the gap between the molecule’s current energy and that dissociation threshold. An excited molecule can be closer to the threshold. Having enough energy makes dissociation possible, and the outcome still depends on how the molecule interacts with the light.

## Two boundaries, two outcomes

```mermaid
flowchart TD
    I["Input interface · Energy exchanged with the surroundings"]
    P["Input interface · Incident light can transfer energy"]
    subgraph L["Boundary A · Liquid water"]
        W["H₂O molecules in the liquid"]
    end
    subgraph M["Boundary B · One H₂O molecule"]
        B["One oxygen bonded to two hydrogens"]
    end
    O["Liquid output · Intact H₂O enters the vapor"]
    F["Molecular outputs · OH and H fragments leave"]

    I --> W
    W -->|evaporation| O
    P --> B
    B -->|if photoabsorption leads to bond cleavage| F
```

Evaporation changes which molecules belong to the liquid. Dissociation changes which atoms are bonded together as a molecule. At the liquid boundary, the outgoing entity is intact H₂O. At the molecular boundary, the incoming exchange can supply energy, and the outgoing entities in this example are OH and H. The interface description can specify these exchanges without specifying how the light was produced or where the fragments go afterward.

This is **partitioned persistence** at two levels. A molecule can outlast the liquid drop it belonged to, and its constituent nuclei can outlast the molecule’s bonding arrangement.

**Try a prediction.** A drop evaporates completely. Which persisted: the drop, its molecules, or their constituent atoms?

In ordinary evaporation, the liquid drop is gone. Its H₂O molecules and their constituent atoms persist.
