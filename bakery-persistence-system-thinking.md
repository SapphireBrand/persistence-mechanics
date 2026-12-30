# Persistence across scale · 10. The bakery work cell

**What persists?** A bakery crew delivers the bread promised for the morning counter, in the right quantities and on time, day after day. The people on shift can change while the work cell keeps meeting those commitments.

Here the boundary encloses one production work cell: the crew on duty, its equipment, and the work from receiving the batch plan to handing over the bread. Taking customer orders and selling bread are outside this boundary. Their relevant effects appear at its interfaces as an order list and a receiving deadline.

## The six pillars of the work cell

| Pillar | What it looks like in the bakery |
|---|---|
| **Capacity** | The crew on shift, mixers, ovens, benches, and tools available inside the work cell. |
| **Map** | Recipes, the batch plan, order quantities, pickup times, and records of ingredients on hand. |
| **Protocol** | A handoff gives the incoming crew the current plan and the state of any batches in progress. Finished trays are labeled and handed over to the counter. |
| **Governor** | The shift lead sets the baking order and decides how to handle shortages, delays, and batches that fail a quality check. |
| **Toll** | Each batch takes ingredients, labor, oven energy, and time. |
| **Margin** | Spare ingredients, unbooked oven time, and trained backup coverage let the crew absorb a failed batch or a last-minute absence. |

```mermaid
flowchart LR
    I["Inputs · Orders and pickup deadlines<br/>Ingredients and utilities"]
    subgraph W["Bakery production work cell"]
        M["MAP · Recipes and batch plan"]
        G["GOVERNOR · Shift lead sets priorities"]
        C["CAPACITY · Crew and equipment"]
        P["PROTOCOL · Shift handoff and labeled tray delivery"]
        T["TOLL · Labor, ingredients, energy, and time"]
        R["MARGIN · Spare stock, oven time, and backup coverage"]
        M --> G --> C
        C --> P
        C --> T
        R --> C
    end
    O["Outputs · Bread of the agreed kind and quality<br/>In the promised quantities, at the counter by opening"]
    I --> M
    I --> C
    P --> O
```

The people in the crew are persistent individuals with boundaries and requirements of their own. The work cell depends on what each role provides. A new baker can use a different sequence of steps and still meet the same output requirements. The handoff must give that baker enough information and time to do the work.

## From a work cell to a business

A bakery business can be partitioned into work cells for taking orders, procuring stock, baking, and selling. In a small shop, one person may fill several roles. The partitions describe the work and its interfaces.

```mermaid
flowchart LR
    U["Customer · Order and pickup time"]
    E["Customer · Bread at the promised time"]
    subgraph B["Bakery business"]
        A["Order intake"]
        S["Procurement"]
        P["Production work cell"]
        F["Counter service"]
        A -->|Quantities and deadlines| P
        S -->|Ingredients available by prep time| P
        P -->|Labeled bread ready by opening| F
        F -->|What sold and what remains| A
    end
    U --> A
    F --> E
```

What crosses the production boundary is an exchange inside the business boundary. Each work cell can be described by what it must receive and deliver, and each has its own six pillars. The business persists when those exchanges fit together over time. A working oven and a staffed counter are useful only if the right bread reaches the counter when it is needed.

**Try a prediction.** An equally skilled baker comes in, but nobody passes on tomorrow's orders or pickup times. What persists?

The crew still has the Capacity to bake. The failed handoff is a **Protocol** problem. It leaves the incoming baker without part of the **Map** needed to fulfill the bakery's commitments.
