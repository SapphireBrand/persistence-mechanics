# System Thinking · When a water tank runs out of reserve

**What had to persist?** The town needed adequate water pressure throughout a two-hour pump outage. In this simplified model, service persists while stored water stays above 20 m³.

Compare two otherwise identical systems. Both have a 100 m³ tank, the same pump, and a town draw of 10 m³ per hour. The pump delivers no water during the outage. Only the starting volume differs.

```mermaid
flowchart TD
    D["Disturbance · Pump unavailable for two hours"]
    C["CAPACITY · 100 m³ tank and refill pump"]
    M["MAP · Level sensor and pressure threshold<br/>Show how much usable water remains"]
    P["PROTOCOL · Sensor reports and pump commands<br/>Link the tank, controller, and pump"]
    G["GOVERNOR · Controller calls for refill<br/>The pump can respond once service returns"]
    T["TOLL · Pumping takes electricity and time"]
    R["MARGIN · Starting volume above the 20 m³ line"]
    A["Start at 35 m³ · 15 m³ of Margin<br/>Reaches the line after 90 minutes"]
    B["Start at 50 m³ · 30 m³ of Margin<br/>Ends the outage at 30 m³ and maintains service"]

    D -->|interrupts replenishment| C
    C -->|stored level is measured| M
    M -->|reading travels through| P
    P --> G
    G -->|commands refill| P
    P -->|activates pump when available| C
    C -->|refilling consumes resources| T
    C -->|starting level sets the reserve| R
    R --> A
    R --> B
```

**Try a prediction.** Would a faster pump prevent the lower-reserve tank from crossing the line during these two hours? The pump is unavailable during that window. At the same draw, the tank needs **more than 20 m³ of starting Margin** to stay strictly above the line until the pump returns.
