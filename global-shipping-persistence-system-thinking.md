# Persistence across scale · 14. Global container shipping

**What persists?** Over months and years, the network keeps accepting cargo at origins and delivering it to destinations within usable time and condition limits. Individual ships, crews, carriers, and routes can change while that service continues.

[Chapter 13](scalable-civic-persistence-system-thinking.md) followed civic coordination across levels of government. Global shipping links independent organizations across national boundaries. The global service is composed of their local operations and the interfaces connecting them.

| Pillar | What it looks like in global shipping |
|---|---|
| **Capacity** | Ships, containers, crews, terminals, cranes, and inland transport inside the network. Each route depends on usable throughput at every required leg and transfer. |
| **Map** | Booking records, manifests, schedules, and tracking events describe the cargo, its location, and its destination. Different participants hold different parts of that picture. |
| **Protocol** | Standard container dimensions and fittings let different equipment handle the same box. Booking, release, and custody procedures specify what information and authorization accompany it. |
| **Governor** | Carriers decide what to accept and when to reroute. Terminals allocate berths and loading slots. Authorities enforce safety and entry requirements at their respective boundaries. |
| **Toll** | Each move takes fuel, labor, equipment time, and handling. A reroute can add sailing time, transfers, and storage. |
| **Margin** | Spare vessel slots, berth and yard space, and usable alternate routes absorb disruptions. Count only the spare capacity that can deliver the extra cargo in time after accounting for other required shipments. |

## One container, several boundaries

```mermaid
flowchart LR
    I["Input · Packed container<br/>Destination, booking, and shipping documents"]
    subgraph S["Global shipping network"]
        A["Origin terminal"]
        B["Ocean carrier"]
        C["Destination terminal"]
        D["Inland carrier"]
        A -->|Load-ready container and manifest details| B
        B -->|Container discharged and identified| C
        C -->|Released container and pickup instructions| D
    end
    I --> A
    D --> O["Output · Correct container delivered<br/>At the agreed destination, in usable condition"]
```

Each operator has its own six pillars. A terminal needs a container it can handle, the information to route it, and authorization to transfer it. Its interface specifies what must arrive and what it must deliver, including timing. How the ship is crewed or how the goods were made stays outside the terminal's description. At the global boundary, transfers between operators are internal exchanges. Delivery to the recipient is an output.

**Try a prediction.** A major port closes. Another port has empty berths, but its rail and truck connections are already full. How much Margin does the alternate port provide?

The berth space can help ships unload if the yard has room. It adds little or no Margin for on-time delivery if the diverted containers cannot leave the port in time. Trace the alternate route through to the destination and account for demand already using each leg. The spare capacity that matters is what can complete the required delivery.
