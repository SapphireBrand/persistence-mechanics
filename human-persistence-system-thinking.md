# Persistence across scale · 9. The human climbing stairs

**What persists?** One person keeps their tissues supplied and continues moving as they go from standing still to climbing a flight of stairs. The [bean seedling](bean-seedling-persistence-system-thinking.md) showed how specialized parts depend on one another's outputs. The stair climb adds a timing requirement: when one part's demand changes, how quickly must the others adjust?

## Coordination through interfaces

```mermaid
flowchart LR
    A["External input · Air at the breathing boundary"]
    X["External output · Exhaled air carries CO₂ away"]
    subgraph H["Individual human · Standing still to climbing stairs"]
        N["Neural control<br/>Capacity · Map · Protocol<br/>Governor · Toll · Margin"]
        M["Leg muscles<br/>Capacity · Map · Protocol<br/>Governor · Toll · Margin"]
        C["Circulation<br/>Capacity · Map · Protocol<br/>Governor · Toll · Margin"]
        B["Breathing and gas exchange<br/>Capacity · Map · Protocol<br/>Governor · Toll · Margin"]
        N -->|Activation signals| M
        M -->|Sensory feedback| N
        N -->|Signals that adjust ventilation| B
        N -->|Signals that adjust heart activity| C
        C -->|Blood arrives for gas exchange| B
        B -->|Blood returns with more oxygen and less CO₂| C
        C -->|Delivers oxygenated blood| M
        M -->|Returning blood carries CO₂| C
    end
    A --> B
    B --> X
```

Read the diagram from the first step. The leg muscles begin doing more work, and their oxygen demand rises. Neural signals associated with movement, feedback from working muscles, and local changes in blood vessels help adjust circulation. Breathing and gas exchange help sustain delivery as the climb continues. **The response to exertion is the behavior of the connected whole.** Each subsystem carries out its own role, and the arrows show selected exchanges that coordinate those roles. [Human exercise study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11467020/)

## One subsystem up close · Circulation

Each box has its own six pillars. Circulation gives us one worked example.

| Pillar | What it does in circulation |
|---|---|
| **Capacity** | The heart, blood, and vessels provide the internal means of moving blood. |
| **Map** | Sensed conditions such as pressure provide information relevant to maintaining flow. |
| **Protocol** | Blood follows vascular routes to and from the exchange interfaces. |
| **Governor** | Mechanisms adjust heart activity and vessel diameter, changing how much blood flows and where it goes. |
| **Toll** | Pumping blood takes energy. |
| **Margin** | Spare delivery capacity gives circulation room to meet a rise in demand. |

Circulation's **Capacity** is closed at its boundary. Its input contract specifies the condition and flow of blood returning from gas exchange. Its output contract specifies the oxygen delivery that working tissue requires, including how soon delivery must rise. These interface requirements describe the relevant environment for circulation. The mechanisms that oxygenate blood and use oxygen belong inside their respective subsystems.

This is **partitioned persistence**. The subsystems are independent in the sense that each can be described through its own boundary and interface requirements. The whole person's ability to keep climbing depends on the subsystems and on how their exchanges fit together over time.

**Try a prediction.** During the first few steps, every subsystem is still operating, but oxygen delivery rises more slowly than muscle demand. Where would you look first?

Start at the circulation–muscle interface. Compare what is delivered with what the muscles now require, then ask how large a gap they can tolerate and for how long. A brief gap can be bridged by the muscles' own energy reserves and other pathways for supplying energy. A sustained gap can limit the work they can do. An interface that meets its requirements at rest can fall short during a transition.
