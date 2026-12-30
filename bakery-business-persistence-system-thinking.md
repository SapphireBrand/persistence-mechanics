# Persistence across scale · 11. The bakery business during a pandemic

**What persists?** A bakery business must keep serving paying customers and earning enough to continue operating. The [bakery work cell](bakery-persistence-system-thinking.md) has a narrower job: turn ingredients and a batch plan into bread ready on time. A pandemic can interrupt the business even while the production work cell remains able to do its job.

This is a hypothetical bakery. Before the pandemic, commuters walked past the storefront, saw the bread, and came in. The bakery had no dedicated customer acquisition function. A steady stream of passersby was an input at its boundary. When commuter foot traffic dried up, the crew could still bake, but customers no longer arrived in sufficient numbers.

## Before the shock · Customers arrive at the storefront

```mermaid
flowchart LR
    I["Input · Passing commuters become walk-in customers"]
    O["Output · Bread handed to paying customers"]
    subgraph B["Bakery business boundary"]
        A["Counter service"]
        G["Owner · Sets the next batch plan"]
        P["Production work cell"]
        A -->|Daily sales and leftovers| G
        G -->|Batch quantities and opening time| P
        P -->|Bread ready by opening| A
    end
    I --> A
    A --> O
```

Counter sales helped the owner estimate demand and plan the next day’s batches. After the shock, those sales still showed what happened at the counter. They gave the owner little information about what people away from the storefront might buy.

## After the shock · The business adds a work cell

```mermaid
flowchart LR
    I["Input · Customer responses and preorder requests"]
    O["Output · Bread handed to customers at agreed pickup times"]
    S["Output · Offers and ordering instructions reach customers"]
    subgraph B["Bakery business boundary"]
        A["Customer acquisition and preorders"]
        G["Owner · Sets cutoffs and batch priorities"]
        P["Production work cell"]
        F["Counter and pickup"]
        G -->|Available products and order cutoffs| A
        A -->|Confirmed quantities and deadlines before planning closes| P
        A -->|Pickup names and times| F
        P -->|Labeled orders ready by pickup| F
    end
    A --> S
    I --> A
    F --> O
```

The owner might do the new work from a phone. It counts as a distinct work cell because it has a job and defined exchanges. It sends an offer out, receives requests, and delivers confirmed orders that production can use. Payment must still come in and bread must still go out. The business can be described through those exchanges without modeling what customers do at home.

## The six pillars at the business boundary

| Pillar | What the change exposes |
|---|---|
| **Capacity** | The crew and equipment can still make bread. The business develops the internal ability to reach customers and handle orders away from the counter. |
| **Map** | Walk-in sales alone give a limited picture of demand. Confirmed preorders add quantities and deadlines the bakery can plan around. |
| **Protocol** | Walk in, choose, and pay gives way to a new sequence for preorders: publish, accept, confirm, pass to production, and hand over at pickup. |
| **Governor** | The owner decides whether to shrink batches, change hours, or commit resources to the new channel. Order cutoffs and limits constrain what the bakery promises. |
| **Toll** | Each batch takes labor, ingredients, energy, and time. Reaching customers and handling orders add work even when baking costs per batch stay the same. |
| **Margin** | Cash reserves and flexibility in shifts and batch sizes give the business time to get the new channel working. |

This is **partitioned persistence** at the business scale. The production cell retains its job and its own six pillars. The business changes which work cells it contains and how their interfaces connect. The new configuration can restore customer access and revenue if the bakery can fulfill those orders and the revenue covers its costs.

**Try a prediction.** Customers respond to the online offers, but confirmed orders arrive after the morning batch plan is set. Has the new work cell solved the problem?

It has restored a way to reach customers. The production interface still falls short on timing. Set the order cutoff early enough for confirmed orders to reach production before planning closes, or give production enough Margin to adjust the plan. A work cell can succeed at its own job while the business falls short at the handoff.
