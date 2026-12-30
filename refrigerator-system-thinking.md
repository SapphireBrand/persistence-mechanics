# System Thinking · How a refrigerator keeps food cold

**What persists?** The food stays within a safe temperature range, even as the door opens, groceries come in warm, and the compressor cycles on and off.

```mermaid
flowchart TD
    H["Disturbance<br/>Open door or warm groceries add heat"]
    C["CAPACITY · Cabinet and cooling hardware<br/>The insulated cabinet holds food.<br/>The compressor and coils remove heat."]
    M["MAP · Temperature reading<br/>The sensor reading represents how cold it is inside."]
    G["GOVERNOR · Thermostat logic<br/>Start cooling at the upper control limit.<br/>Stop cooling at the lower control limit."]
    P["PROTOCOL · Control signals<br/>The sensor reports temperature.<br/>The controller sends an on/off command to the compressor."]
    T["TOLL · Electricity and time<br/>The compressor draws power while it runs.<br/>Pulling the temperature back down takes time."]
    R["MARGIN · Thermal buffer<br/>The gap between the normal operating temperature<br/>and the upper safe limit gives the system room to warm."]

    H -->|warms the interior| C
    C -->|temperature is sensed| M
    M -->|reading via Protocol| G
    G -->|issues an on or off command| P
    P -->|switches the compressor| C
    C -->|cooling incurs a cost| T
    C --- R
```

**Try a prediction.** The door is left ajar. The sensor reads correctly, the thermostat calls for cooling, and the compressor runs continuously. Can the refrigerator still lose persistence?

Yes. If heat enters faster than the cooling hardware can remove it, the **Margin** shrinks until the interior crosses the upper safe limit. The control loop can work as designed while the system still fails to keep food cold.
