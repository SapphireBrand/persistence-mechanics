# System Thinking · When the bus stop moves and the Map stays put

**What persists?** Riders can find and board their bus as routes and stops change.

A city moves a stop across a major intersection. Buses serve the new stop on schedule. The trip planner and street signs still send riders to the old stop, where they wait while buses pass with empty seats. This is a hypothetical case designed to isolate Map.

```mermaid
flowchart TD
    D["Disturbance · The stop moves"]
    C["CAPACITY · Buses, drivers, and seats"]
    M["MAP · Trip planner and signs still show the old stop"]
    P["PROTOCOL · Riders follow directions and wait at the listed stop"]
    G["GOVERNOR · Dispatch keeps buses on the revised schedule"]
    T["TOLL · Fuel and driver time per run"]
    R["MARGIN · Spare seats and time in the schedule"]
    F["Failure · Riders and buses arrive at different places"]

    D --> G
    G -->|serves the new stop| C
    M -->|directs riders to the old stop| P
    P --> F
    C --> F
    C -->|operating a run consumes resources| T
    R -->|absorbs ordinary crowds and delays| C
```

**Try a prediction.** If the city adds another bus, will riders waiting at the old stop catch it?

They still need directions to the new stop. Correcting the Map reconnects riders and buses using the same fleet and schedule.
