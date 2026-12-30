# System Thinking · The brake valve shortage that stopped Toyota assembly

**What had to persist?** Toyota needed a steady supply of every required part to keep its vehicle assembly lines running.

In February 1997, a fire at supplier Aisin cut off Toyota’s main source of a small brake proportioning valve. Toyota and Aisin held only two or three days’ worth of stock. Assembly stopped when the available valves ran out. Other suppliers set up emergency production, and assembly plants reopened after two days of shutdown. [University of Tokyo case study](https://merc.e.u-tokyo.ac.jp/mmrc/dp/pdf/MMRC433_2013.pdf) · [Nishiguchi and Beaudet’s study of the recovery](https://shop.sloanreview.mit.edu/store/the-toyota-group-and-the-aisin-fire)

| Pillar | What it looks like at Toyota |
|---|---|
| **Capacity** | Assembly plants and the tooling that makes brake valves. The fire took out the main source of valve production. |
| **Map** | Parts lists and engineering drawings identify which valve each vehicle needs and specify how to make it. |
| **Protocol** | Ordering, delivery, and assembly connect valve production to the line. During recovery, suppliers share specifications and coordinate deliveries. |
| **Governor** | Production managers decide when to stop and restart assembly and coordinate the switch to emergency supply. |
| **Toll** | Labor, materials, and machine time go into each valve. Setting up emergency production takes additional effort. |
| **Margin** | Spare valves buy time. The ability of other suppliers to take over limits how long a stoppage lasts. |

## When the buffer ran out

Both tracks run left to right through the same milestones. The spacing is schematic.

```mermaid
flowchart LR
    subgraph I["Inventory"]
        direction LR
        I1["Fire cuts supply"] --> I2["Assembly uses spare valves"] --> I3["Stock runs out"] --> I4["Usable valves arrive"]
    end
    subgraph R["Recovery"]
        direction LR
        R1["Emergency sourcing begins"] --> R2["Suppliers set up production"] --> R3["Assembly stopped"] --> R4["Assembly restarts"]
    end
    I1 -.- R1
    I2 -.- R2
    I3 -.- R3
    I4 -.- R4
```

The fire reduced **Capacity**. The **Margin** was too small to keep assembly running until usable replacements arrived. The gap between stockout and restored supply is the stoppage.

**Try a prediction.** Could Toyota have kept the lines running with the same inventory?

Yes, if a backup source could deliver usable valves before stock ran out. Carrying more stock gives the system more time. Arranging faster replacement supply reduces the time the stock has to cover.
