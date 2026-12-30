# System Thinking · When Black Monday’s ticker fell behind

**What had to persist?** Market participants needed a timely picture of completed trades to coordinate decisions while prices and orders were changing rapidly.

During the October 1987 crash, the GAO found that last-sale ticker reports lagged by up to two hours on October 19 and 20. A reported price could accurately describe a completed trade while arriving too late to describe current conditions. Reporting delays were one of several strains on the market during the crash. [GAO investigation](https://www.gao.gov/assets/ggd-88-38.pdf) · [Federal Reserve analysis](https://www.federalreserve.gov/pubs/feds/2007/200713/200713pap.pdf)

```mermaid
flowchart TD
    D["Disturbance · Trading surges and prices change rapidly"]
    C["CAPACITY · Trading and reporting infrastructure<br/>Can process a limited volume of messages"]
    P["PROTOCOL · Last-sale reporting<br/>Completed trades reach the ticker late"]
    M["MAP · Traders’ picture of market prices<br/>Displayed prices describe earlier conditions"]
    G["GOVERNOR · Trading and exchange controls<br/>Participants adjust orders, and exchanges manage trading"]
    T["TOLL · Work to process each order and report<br/>Matching, recording, and publishing take resources"]
    R["MARGIN · Spare processing capacity<br/>Allows a surge before the backlog makes reports stale"]

    D -->|uses spare throughput| R
    R -->|when exhausted, messages queue| C
    C -->|backlog delays publication| P
    P -->|old trades update the display| M
    M -->|informs decisions| G
    G -->|orders add processing work| C
    C -->|processing consumes resources| T
```

**Try a prediction.** If a trader can see the exact time of each sale, does that solve the problem?

A timestamp lets the trader recognize that a report is stale. It cannot supply the missing picture of recent trades. The Protocol has to deliver information within the time available to act on it.
