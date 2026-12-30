# System Thinking · How Bodie lost the people who kept it running

**What had to persist?** A year-round mining town needed enough workers to operate its mines and enough customers to sustain local businesses.

Rich gold deposits drew people to Bodie, California, in the late 1870s. By 1881, the richest mines were becoming depleted, and miners and business owners were leaving for more lucrative places. By 1886, about 1,500 people remained. This diagram focuses on that first decline. Fires and a temporary mining revival came later, and Bodie became a ghost town in the 1940s. [California State Parks history of Bodie](https://www.parks.ca.gov/pages/509/files/BodieSHPFinalWebLayout2016.pdf)

```mermaid
flowchart TD
    D["Disturbance · Rich deposits dwindle and better prospects draw people elsewhere"]
    C["CAPACITY · Workable ore, mine crews, and local tradespeople"]
    M["MAP · Mine surveys and assessments of which deposits are worth working"]
    P["PROTOCOL · Extraction, milling, freight, and local trade"]
    G["GOVERNOR · Owners and managers decide which mines to work and where to invest"]
    T["TOLL · Wages, fuel, supplies, and processing effort"]
    R["MARGIN · Spare crews, cash reserves, and other viable mines"]
    L["Fewer workers and households remain"]
    B["Local businesses lose customers and some leave"]

    D --> L
    L -->|fewer people to work mines and shops| C
    M --> G
    T -->|costs shape investment decisions| G
    G -->|allocates crews and funds| C
    C -->|people and equipment keep goods moving| P
    P -->|operating consumes resources| T
    R -->|can absorb an individual closure| C
    L --> B
    B -->|fewer local services make staying harder| L
```

The feedback loop is a Persistence Mechanics interpretation of the documented departures. A building or piece of machinery can remain in place after the crew needed to use it has gone.

**Try a prediction.** If the mills and shops are still standing, does the town still have the same Capacity? Only to the extent that people remain to operate them and enough demand remains to sustain their work.
