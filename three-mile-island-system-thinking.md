# System Thinking · When a relief valve stays open

**What had to persist?** Three Mile Island Unit 2 needed to keep its core covered with coolant and continue removing heat after the reactor shut down.

On March 28, 1979, a failure in the plant’s secondary system interrupted heat removal. The reactor shut down automatically. A relief valve opened as pressure rose in the primary cooling system, then stuck open when it should have closed. The control room indication led operators to believe the valve had closed while coolant continued escaping. The core was eventually uncovered and partially melted. [Nuclear Regulatory Commission accident summary](https://www.nrc.gov/regulations-legislation/fact-sheets-brochures/backgrounder-on-the-three-mile-island-accident)

```mermaid
flowchart TD
    C["CAPACITY · Coolant, pumps, and heat removal equipment"]
    M["MAP · Control room indications<br/>Operators believed the relief valve was closed"]
    P["PROTOCOL · Control signals and instrument reports"]
    G["GOVERNOR · Pressure control and relief valve<br/>The valve should close once pressure falls"]
    T["TOLL · Pumping and heat removal require power and equipment"]
    R["MARGIN · Coolant inventory above the minimum needed to cover the core"]
    F["Valve stays open and coolant escapes"]
    O["Core is uncovered and damaged"]

    G -->|valve fails to close| F
    G -->|instrument indication travels through| P
    P -->|gives operators the impression the valve is closed| M
    M -->|shapes operator response| G
    F -->|depletes coolant| C
    C -->|falling inventory uses up the buffer| R
    R -->|core coverage is lost| O
    C -->|operating equipment consumes resources| T
```

**Try a prediction.** If the display had accurately shown that the valve was open, would it have closed? The valve would still have been stuck. An accurate **Map** could have helped operators recognize the loss sooner. The mechanical failure was in the **Governor**, and the misleading indication made it harder to respond.
