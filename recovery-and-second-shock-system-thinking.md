# System Thinking · Recovery and the second shock

**What has to persist?** The town needs adequate water pressure throughout two pump outages and the recovery interval between them. In this simplified model, pressure is adequate whenever the tank holds **more than 20 m³**. Reaching the line counts as a service failure, even if pressure later returns.

The first outage ends without a service interruption. The pump restarts and the tank begins to refill, but the town is still vulnerable to a repeat outage. Three milestones matter: **replenishment resumes**, **the tank can withstand another two-hour outage**, and **the original reserve is restored**.

## The six pillars during recovery

```mermaid
flowchart TD
    C["CAPACITY · Tank and pump<br/>The tank holds 100 m³. The restored pump supplies 15 m³/h."]
    M["MAP · Water level reading and pressure threshold<br/>Show how much water remains above 20 m³."]
    P["PROTOCOL · Sensor reports and pump commands<br/>Carry information and commands between equipment."]
    G["GOVERNOR · Refill controller<br/>Keeps the pump on during recovery until the tank reaches 55 m³."]
    T["TOLL · Electricity and pump time<br/>Refilling consumes resources while the town keeps drawing water."]
    R["MARGIN · Stored water above the pressure line<br/>Buys time whenever the pump is unavailable."]
    D["DISTURBANCE · Pump outage<br/>Town draw continues at 10 m³/h."]

    C -->|tank level is measured| M
    M -->|reading travels through| P
    P -->|reports the level| G
    G -->|sends refill commands through| P
    P -->|activates the available pump| C
    C -->|pumping uses resources| T
    C -->|current volume determines| R
    D -->|interrupts replenishment| C
    D -->|continued draw uses up reserve| R
```

## One outage, two possible recovery windows

The tank starts at **55 m³**. Both outages last **two hours**, and the town draws **10 m³/h** throughout. When the pump returns, it adds **15 m³/h**, so the tank gains a net **5 m³/h** until the controller stops refilling at 55 m³. The two scenarios differ only in when the second outage begins.

```mermaid
flowchart TD
    A["Hour 0 · First outage begins<br/>55 m³ stored, 35 m³ of Margin"]
    B["Hour 2 · Pump restarts<br/>35 m³ stored, 15 m³ of Margin<br/>Pressure stayed adequate"]
    E["Hour 3 · Early second outage<br/>40 m³ stored, 20 m³ of Margin"]
    L["Hour 4 · Later second outage<br/>45 m³ stored, 25 m³ of Margin"]
    F["Hour 5 · Early outage ends<br/>20 m³ stored. Required line reached.<br/>Service failed at the endpoint."]
    S["Hour 6 · Later outage ends<br/>25 m³ stored. Pressure stayed adequate.<br/>5 m³ of Margin remains."]

    A -->|two hours of draw, no inflow| B
    B -->|one hour of net refill| E
    B -->|two hours of net refill| L
    E -->|two hours of draw, no inflow| F
    L -->|two hours of draw, no inflow| S
```

| Time after the first pump restart | Tank volume if no second outage has begun | Margin | Can it withstand two hours without pumping? |
|---|---:|---:|---|
| Immediately | 35 m³ | 15 m³ | No. It would reach the line after 90 minutes. |
| 1 hour | 40 m³ | 20 m³ | No. It would reach the line exactly when the outage ends. |
| 2 hours | 45 m³ | 25 m³ | Yes. It would finish 5 m³ above the line. |
| 4 hours | 55 m³ | 35 m³ | Yes. The original reserve is fully restored. |

## How much recovery is enough?

A two-hour outage consumes 20 m³. To stay strictly above the pressure line through the outage, the tank needs **more than 20 m³ of Margin** at its start. At restart it has 15 m³. Adding 5 m³ at a net 5 m³/h takes one hour, so the tank can withstand the repeat outage **once more than one hour of refill has elapsed**. Restoring the entire original reserve takes four hours, assuming uninterrupted refill.

The first pump restart restores **Capacity** to replenish water immediately. **Margin** rebuilds at the rate left over after ordinary demand is served. That rate explains why a working pump and adequate pressure can coexist with vulnerability to the next outage.

**Try a prediction.** Suppose the pump restarts but can deliver only 10 m³/h. If ordinary draw stays at 10 m³/h, how long until the town can withstand another two-hour outage?

The tank would hold at 35 m³ while the pump runs. Pressure would be adequate, but the 15 m³ reserve would never grow at that draw. To rebuild it, inflow must exceed draw for some period.

**Connection to Toyota.** A production line can restart as soon as replacement valves arrive. If assembly uses valves as fast as they arrive, spare inventory stays low. The next disruption tests how much stock has accumulated since the restart. See [Toyota’s brake valve shortage](toyota-system-thinking.md) and the [original pump outage case](pump-outage-system-thinking.md).
