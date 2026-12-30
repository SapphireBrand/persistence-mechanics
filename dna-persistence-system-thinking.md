# Persistence across scale · 4. DNA

**What persists?** A DNA sequence can persist across generations of molecules. The double helix that first carried it can come apart, and both original strands can eventually be lost, while descendants still carry the same sequence.

This adds a criterion to the scale series. With the enzyme, we tracked the chain, fold, and function of a molecule. Here, we track whether a particular sequence remains represented in a **lineage of copies**. For this example, the criterion is that at least one descendant duplex carries the original sequence at each generation we observe.

## One duplex becomes two

When cellular machinery copies a DNA duplex, the original strands separate and each serves as a template. If copying is accurate, both resulting duplexes carry the original sequence information. Each contains one original strand and one newly made complementary strand.

```mermaid
flowchart TD
    A["Starting duplex<br/>Original strands A and B paired together"]
    A --> L["Original strand A serves as a template"]
    A --> R["Original strand B serves as a template"]
    L --> D1["Daughter duplex 1<br/>Original A paired with newly made B"]
    R --> D2["Daughter duplex 2<br/>Newly made A paired with original B"]
    D1 --> O["Later descendants can carry the same sequence<br/>with neither original strand present"]
    D2 --> O
```

The original pairing ends during copying. Its constituent strands can persist in separate duplexes. The sequence can persist after those strands are gone. This is **partitioned persistence** across both structure and time: the strands belong to physical duplexes, while the lineage can carry the same sequence through successive duplexes.

## The six pillars of sequence persistence

The boundary here is the **copying system responsible for preserving a sequence lineage**. The DNA presents a template at its interface with that system.

| Pillar | What it does in the copying system |
|---|---|
| **Capacity** | Internal molecular machinery can read a template and build a complementary strand. |
| **Map** | The order of bases in the template embodies the sequence to be carried forward. |
| **Protocol** | Complementary base pairing connects each position on the template to a corresponding position on the new strand. |
| **Governor** | Base selection and error correction constrain which changes are carried into completed copies. |
| **Toll** | Building and checking a new strand consumes molecular resources and takes time. |
| **Margin** | Multiple faithful copies give the lineage room to lose or damage one copy while retaining the sequence in another. |

## What crosses the copying boundary?

```mermaid
flowchart LR
    I["Input interface<br/>Readable DNA template, building blocks,<br/>and conditions that support copying"]
    subgraph S["Copying system boundary"]
        C["CAPACITY · Copying machinery"]
        M["MAP · Template sequence as read"]
        P["PROTOCOL · Complementary base pairing"]
        G["GOVERNOR · Base selection and error correction"]
        T["TOLL · Resources and time spent copying"]
        C --> P
        M --> P
        G -->|constrains errors| P
        P -->|uses resources| T
    end
    O["Output interface<br/>Completed DNA copies that meet the fidelity requirement"]
    R["MARGIN · Faithful copies beyond the minimum needed<br/>can absorb the loss of one copy"]
    I --> M
    I --> C
    P --> O
    O -->|faithful copies add redundancy at the lineage level| R
```

The input contract specifies what must arrive in usable form. The output contract specifies what counts as a usable copy. For the particular sequence tracked here, a copy must match the original sequence across the region of interest. The environment is described at those interfaces. How the building blocks are supplied and what happens to the copies afterward are outside the copying system’s description.

**Try a prediction.** The two original strands are gone. One descendant carries a copying error, while another still carries the original sequence. What persisted?

The original molecule and its strands are gone. The original sequence persists in the faithful branch. If every remaining copy changes at the same tracked position, the lineage of molecules can continue while the original sequence ceases to be represented.
