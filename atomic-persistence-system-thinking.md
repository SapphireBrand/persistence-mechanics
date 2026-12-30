# Persistence across scale · 1. The helium atom

**What persists?** Start with a neutral helium atom in its ground state. Track whether it remains helium and whether it remains neutral during an encounter with light. The nucleus has two protons, which identify the element. Two bound electrons make the atom neutral. If it loses one electron, it becomes a positively charged helium ion with one bound electron.

## The six pillars

| Constraint | Pillar | In neutral helium |
|---|---|---|
| Finiteness | **Capacity** | The nucleus and bound electrons are the internal constituents. Their interactions support bound atomic states. |
| Finiteness | **Margin** | The energy gap from the current state to the first ionization threshold. An excited state lies closer to that threshold than the ground state does. |
| Conservation | **Map** | The atom’s physical organization embodies the distinctions being tracked. Proton count identifies helium, and bound electron count determines whether it is neutral. |
| Conservation | **Protocol** | Electromagnetic coupling provides a way to exchange energy with light through absorption and emission. |
| Causality | **Toll** | Ionizing the atom requires enough energy to free an electron from its starting state. |
| Causality | **Governor** | Conservation laws and quantum transition rules constrain which changes can occur. These constraints act passively. |

```mermaid
flowchart TD
    subgraph A["Neutral helium atom"]
        C["CAPACITY · Nucleus and two bound electrons"]
        M["MAP · Two protons identify helium<br/>Two bound electrons make it neutral"]
        P["PROTOCOL · Electromagnetic coupling to light"]
        G["GOVERNOR · Conservation laws and transition rules"]
        T["TOLL · Energy required to free an electron"]
        R["MARGIN · Energy gap from the current state<br/>to the first ionization threshold"]
        C -->|embodies| M
        P -->|provides a route for energy transfer| T
        G -->|constrains possible transitions| P
        R ---|same threshold viewed from the starting state| T
    end
```

For this particular transition, **Toll** and **Margin** refer to the same gap from two perspectives. Toll describes the minimum energy required to remove the electron. Margin describes how far the current state is from that threshold. A photon above the threshold can make single-photon ionization energetically possible. The threshold alone does not tell us whether a particular photon will be absorbed.

## Interfaces and partitioned persistence

```mermaid
flowchart LR
    I["INPUT INTERFACE<br/>An incident photon can transfer energy"]
    subgraph A["Atomic system boundary"]
        N["Nuclear subsystem<br/>Two protons before and after"]
        E["Electronic state<br/>Two bound electrons before<br/>One bound electron after"]
        N --- E
    end
    O["OUTPUT INTERFACE<br/>An electron leaves if photoionization occurs"]
    I -->|if absorbed and ionization occurs| E
    E -->|outgoing electron| O
```

The interface description specifies what can enter and leave the atomic system. On input, the photon can transfer energy. On output, an electron can escape. Those exchanges define the relevant environment for this example without requiring a model of how the photon was produced or where the electron goes afterward.

The nuclear subsystem retains its two protons through the event. The electronic state changes, and the whole loses its neutrality. This is a first example of **partitioned persistence**: a subsystem can retain the property that defines it while the larger system loses a property of its own.

**Try a prediction.** After one electron escapes, which descriptions still apply: helium, neutral helium, or a bound atomic system?

It is still helium and still has one bound electron. Neutrality is the property that failed to persist.
