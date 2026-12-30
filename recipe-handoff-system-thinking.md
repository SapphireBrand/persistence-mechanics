# System Thinking · When a recipe loses its units

**What had to persist?** The intended baking temperature had to survive the handoff from the recipe writer to the cook.

A writer sends “Bake at 180,” intending 180 °C (356 °F). The cook’s oven is set to Fahrenheit, so the cook sets it to 180 °F (about 82 °C). The oven reaches the selected temperature, but the food cooks far more slowly than the recipe assumes.

```mermaid
flowchart TD
    M["MAP · Recipe writer’s target<br/>180 °C for this dish"]
    P["PROTOCOL · Written recipe handoff<br/>The message says ‘180’ without a unit"]
    G["GOVERNOR · Cook and thermostat<br/>The cook selects 180 °F, and the thermostat holds it"]
    C["CAPACITY · Oven and heating element<br/>Can reach the intended temperature"]
    T["TOLL · Electricity and baking time"]
    R["MARGIN · Time to catch and correct a setting<br/>before the dish is needed"]
    F["Outcome · At the planned finish time,<br/>the dish can still be underbaked"]

    M --> P --> G
    G -->|sets the oven temperature| C
    C -->|heating takes energy and time| T
    C -->|runs at the lower setting| F
    R -->|allows a correction if spotted early| G
```

**Try a prediction.** Would a more powerful oven solve the problem? It could reach 180 °F faster. The repair is to send a temperature with its unit, then convert it or switch the oven’s display before setting it. **Protocol** preserves the meaning of the number across the handoff.
