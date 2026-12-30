# System Thinking · How two balloons stay aloft

**What persists?** Each balloon retains enough lift to carry its own weight and its load. The helium balloon starts with a finite charge of lifting gas. The hot-air balloon can replenish heat while it flies.

## Helium balloon · A finite charge of lifting gas

A small leak lets helium escape. As the flexible balloon shrinks, it displaces less air and has less lift available to carry its load. The initial lift reserve lets it stay aloft for a time.

```mermaid
flowchart TD
    C["CAPACITY · Envelope volume and helium charge<br/>Provide lift to carry the envelope and load"]
    M["MAP · Physical separation of gases<br/>The envelope preserves a helium-rich interior"]
    P["PROTOCOL · Envelope and sealed neck<br/>Limit gas exchange during normal use"]
    G["GOVERNOR · Envelope tension<br/>Passively limits expansion as pressure rises"]
    T["TOLL · Helium and filling work<br/>Resources are spent to inflate the balloon"]
    R["MARGIN · Initial lift reserve<br/>Extra lift above the weight it must carry"]
    D["Disturbance · A small leak lets helium escape"]
    F["Failure · The balloon can no longer stay aloft"]

    M -->|preserves the gas difference that provides lift| C
    P -->|retains the helium charge| M
    G -->|constrains volume| C
    T -->|fills the envelope| C
    D -->|reduces usable lift| C
    C -->|lift loss uses up the reserve| R
    R -->|lift falls below the required level| F
```

The envelope constrains shape and expansion passively. Once the balloon is filled, it has no onboard way to replace lost helium.

## Hot-air balloon · Lift maintained by adding heat

A hot-air balloon is open at the bottom by design. Here the disturbance is an unintended opening higher in the envelope that lets hot air escape faster. The pilot can add heat to compensate for some of the additional loss.

```mermaid
flowchart TD
    C["CAPACITY · Envelope, burner, and fuel<br/>Hold warm air and provide heat to sustain lift"]
    M["MAP · Flight instruments and observations<br/>Show altitude, climb or descent, and envelope temperature"]
    P["PROTOCOL · Air and heat pathways<br/>The mouth admits air, the burner heats it,<br/>and the vent releases hot air"]
    G["GOVERNOR · Pilot and controls<br/>Adjust burner and vent in response to flight conditions"]
    T["TOLL · Fuel consumed<br/>Adding heat draws down the fuel supply"]
    R["MARGIN · Spare heating output and fuel reserve<br/>Allow compensation for extra heat loss"]
    D["Disturbance · Hot air escapes through an unintended opening"]
    F["Failure · Heat loss exceeds sustainable heating<br/>and lift falls below the required level"]

    D -->|reduces lift and can start a descent| M
    C -->|sets available heating output| P
    M -->|informs a correction| G
    G -->|calls for more heat| P
    P -->|heats the air and helps restore lift| M
    P -->|burning consumes fuel| T
    R -->|supports extra heating| G
    D -->|if the burner cannot keep up| F
```

**Try a prediction.** If the leak gets bigger, which balloon can defend its lift? The helium balloon spends its existing lift reserve as it leaks. The hot-air balloon can spend fuel to replace lost heat, as long as its burner can keep up and fuel remains. In both cases, the failure threshold is the same: usable lift falls below what the balloon must carry.
