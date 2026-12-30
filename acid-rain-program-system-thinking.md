# System Thinking · How the Acid Rain Program put a Toll on emissions

**What had to persist?** Power plants had to keep supplying electricity while keeping their combined sulfur dioxide emissions within a shared limit.

The 1990 Clean Air Act amendments established the Acid Rain Program, which began in 1995. The sulfur dioxide program capped emissions from covered power plants and required each source to hold one allowance for every ton emitted. Plants could trade allowances or save unused ones for later. Even a plant that received an allowance for free gave up the option to sell or save it when it used it. [EPA Acid Rain Program](https://www.epa.gov/acidrain/acid-rain-program)

## The six pillars

```mermaid
flowchart TD
    C["CAPACITY · Power plants, fuel, and pollution controls<br/>Generate electricity and provide ways to cut emissions"]
    M["MAP · Emissions and allowance records<br/>Show tons emitted and allowances held"]
    P["PROTOCOL · Monitoring, reporting, and reconciliation<br/>Record emissions and trades, then reconcile accounts annually"]
    G["GOVERNOR · Emissions cap and EPA enforcement<br/>Set the overall allowance supply and require coverage"]
    T["TOLL · One allowance per ton emitted<br/>Using it gives up the option to sell or save it"]
    R["MARGIN · Banked allowances<br/>Give a plant room to cover unexpectedly high emissions"]

    C -->|generates power and produces emissions| P
    P -->|updates the records| M
    M -->|shows whether emissions are covered| G
    G -->|requires an allowance for each ton| T
    T -->|gives plants an incentive to reduce emissions| C
    R -->|covers unexpected emissions| P
```

## The choice at one plant

```mermaid
flowchart LR
    A["Plant considers one additional ton of sulfur dioxide"]
    A -->|Emit the ton| B["Use one allowance<br/>Give up its sale or future use"]
    A -->|Avoid the ton| C["Pay to reduce emissions<br/>Keep the allowance to sell or bank"]
    B --> D["Both choices operate within the shared allowance supply"]
    C --> D
```

**Try a prediction.** If one plant buys allowances and keeps emitting, has the program failed? A trade moves allowances between plants without increasing the total issued. To evaluate the program, look at emissions across covered plants and account for allowances banked in earlier years. The **Governor** sets and enforces the shared limit. The **Toll** gives each plant a reason to compare the cost of cutting emissions with the value of an allowance.

**Connection to the shared pond.** Both cases put a cost on an individual action that affects a shared resource. The pond charges a fee per fish. The Acid Rain Program requires an allowance per ton and limits how many allowances are issued.
