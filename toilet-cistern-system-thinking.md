# System Thinking · When a toilet cistern won’t stop filling

**What has to persist?** After each flush, the cistern must refill to its normal level and stop drawing water. That leaves enough water for the next flush without a continuous flow into the bowl.

As the cistern refills, the float rises and its linkage sends a shutoff command to the inlet valve. In this example, the float and linkage work, but the valve itself sticks open. The water rises past the normal fill line. When it reaches the overflow tube, excess water drains into the bowl while the supply keeps running.

```mermaid
flowchart TD
    C["CAPACITY · Cistern and water supply<br/>Store water for the next flush and replenish it"]
    M["MAP · Float height<br/>Represents the water level"]
    P["PROTOCOL · Float linkage<br/>Carries the float’s motion to the inlet valve"]
    G["GOVERNOR · Inlet valve<br/>Should shut off flow at the fill line"]
    T["TOLL · Water drawn from the supply<br/>A normal refill uses one tankful"]
    R["MARGIN · Space above the fill line<br/>Allows a small overshoot before overflow"]
    F["Failure · The valve sticks open<br/>The shutoff command reaches it, but flow continues"]
    O["Overflow tube carries excess water into the bowl"]

    C -->|rising water lifts the float| M
    M -->|moves the linkage| P
    P -->|commands shutoff| G
    G -->|normally stops inflow| C
    G -->|valve sticks open| F
    F -->|continued flow draws more water| T
    F -->|water rises past the fill line| R
    R -->|water reaches the overflow opening| O
```

**Try a prediction.** If you add more space between the fill line and the overflow opening, will the cistern stop running?

It will take longer to reach the overflow opening, but water will keep entering. The extra space adds **Margin**. Restoring the valve’s ability to shut off flow repairs the **Governor**.
