# System Thinking · A shared pond with no fee per fish

**What has to persist?** The village needs enough breeding fish in its pond to replenish the catch from year to year.

Anyone in the village can fish. Fishers spend time and effort catching fish, and everyone logs their catch at the landing. There is no fee per fish. Each fisher gets the benefit of an additional catch, while the whole village shares the cost of a smaller breeding stock.

```mermaid
flowchart TD
    C["CAPACITY · Fish stock and habitat<br/>Support the catch and the next generation"]
    M["MAP · Stock counts and catch records<br/>Show how much was taken and what remains"]
    P["PROTOCOL · Shared landing and catch log<br/>Fishers report each catch"]
    G["GOVERNOR · Village council<br/>Sets and enforces fishing rules"]
    T["TOLL · Time and effort, but no fee per fish<br/>Each catch removes a fish from the shared stock"]
    R["MARGIN · Breeding fish above the minimum<br/>Buffer a poor spawning season or a surge in catches"]

    C -->|supplies the catch| P
    P -->|updates the shared records| M
    M -->|informs fishing rules| G
    G -->|sets the fee per fish| T
    P -->|each catch draws down the stock| C
    C -->|fish above the breeding minimum provide a buffer| R
```

## Two versions of the same season

The counts are illustrative. Both versions start with 100 fish and add 20 through reproduction. In the second version, assume the fee reduces the total catch from 30 to 20 fish.

```mermaid
flowchart LR
    S["Same starting stock<br/>100 fish"] --> B["Same replenishment<br/>20 fish added"]
    B --> A["No fee per fish<br/>30 caught"]
    B --> F["Fee per fish<br/>20 caught"]
    A --> E["90 fish at season end<br/>Stock falls by 10"]
    F --> N["100 fish at season end<br/>Stock holds steady"]
```

**Try a prediction.** If the council doubles the fee and villagers still take 30 fish, what happens to the stock?

It still ends the season at 90 fish. The **Governor** sets the fee. The fee adds to the **Toll** each fisher pays for taking another fish. It protects the stock only if it changes the catch.
