# System Thinking · A speed limit without an automatic backstop

**What had to persist?** Amtrak Train 188 needed to remain within the safe speed limits for each section of track as it traveled through Philadelphia.

On May 12, 2015, the train entered the 50 mph Frankford Junction curve at 106 mph and derailed. The NTSB concluded that the engineer likely believed he had already passed the curve. It also found that positive train control or another system enforcing the speed restriction could have prevented the derailment. No such automatic enforcement was in place at that location at the time. [NTSB investigation report](https://www.ntsb.gov/investigations/AccidentReports/Reports/RAR1602.pdf)

```mermaid
flowchart TD
    C["CAPACITY · Track, locomotive, and brakes"]
    M["MAP · Route, speed limits, and estimated train position<br/>The engineer likely believed the curve was behind him"]
    P["PROTOCOL · Operating rules and cab commands<br/>Connect route restrictions and the engineer’s decisions to the controls"]
    G["GOVERNOR · Engineer’s speed control<br/>No automatic backstop enforced the curve limit"]
    T["TOLL · Braking takes time and distance<br/>Reducing speed dissipates energy"]
    R["MARGIN · Distance and time before the curve<br/>Give the train room to slow"]
    F["Train enters the 50 mph curve at 106 mph and derails"]

    M -->|informs speed decisions| G
    G -->|issues throttle or brake commands through| P
    P --> C
    C -->|slowing takes time and distance| T
    G -->|without timely braking| R
    R -->|the opportunity to slow is lost| F
```

**Try a prediction.** What changes if the engineer makes the same location error but an independent system knows the train’s position and enforces the limit? It can apply the brakes in time to prevent entry at excessive speed. The engineer’s **Map** error explains the immediate decision. The missing backup **Governor** explains why that error could pass through to the train’s motion unchecked.
