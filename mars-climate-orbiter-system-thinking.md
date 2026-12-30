# System Thinking · When a thruster report changes meaning

**What had to persist?** The navigation team needed a reliable estimate of the Mars Climate Orbiter’s trajectory as small thruster firings changed its motion.

Ground software reported thruster impulse in pound-force seconds. The navigation software treated the values as newton-seconds, as specified by the interface. An impulse reported as 1 therefore meant about 4.45 newton-seconds at the source and 1 newton-second at the destination. The discrepancy accumulated in the trajectory estimate and contributed to the loss of the spacecraft. [NASA mishap investigation](https://discovery.larc.nasa.gov/PDF_FILES/MCO_report_2.pdf)

```mermaid
flowchart LR
    C["CAPACITY · Thrusters, tracking stations, and ground computers"]
    S["Ground software reports impulse<br/>1 pound-force second"]
    P["PROTOCOL · Units at the software interface<br/>Receiver reads 1 newton-second"]
    M["MAP · Estimated trajectory<br/>Thruster effects are understated"]
    G["GOVERNOR · Navigation team<br/>Reviews the estimate and plans corrections"]
    T["TOLL · Propellant and staff time<br/>Each trajectory correction costs resources"]
    R["MARGIN · Clearance and correction opportunities<br/>Room to absorb trajectory error before arrival"]

    C --> S --> P --> M --> G
    G -->|commands a correction| C
    G -->|correction consumes resources| T
    M -->|errors can leave too little clearance| R
```

**Try a prediction.** Would sending the same files twice as often fix the problem?

No. Each message would still be interpreted in the wrong units. A known impulse sent through both programs before flight could have checked whether the interface preserved its physical meaning.
