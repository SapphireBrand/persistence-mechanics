# System Thinking · How a library keeps books findable

**What persists?** Readers can find and borrow books even as copies circulate, change hands, and return to the shelves.

```mermaid
flowchart TD
    C["CAPACITY · Collection, shelves, and staff<br/>The library can store books and process returns."]
    M["MAP · Catalog, call numbers, and shelf order<br/>The catalog says where a copy belongs.<br/>Shelf order makes that location usable."]
    P["PROTOCOL · Checkout, return, and shelving<br/>Scan the barcode, update the copy’s status,<br/>and shelve it by call number."]
    D["Disturbance<br/>A returned book goes onto the wrong shelf."]
    X["Catalog: available<br/>Expected shelf: book missing"]
    G["GOVERNOR · Exception handling<br/>Staff investigate missing copies, correct their status,<br/>and reshelve books they recover."]
    T["TOLL · Staff time and effort<br/>Every return takes handling.<br/>A misplaced book takes extra searching."]
    R["MARGIN · Spare copies and staff time<br/>Another copy can serve the reader.<br/>Time reserved for shelf checks helps restore access."]

    C -->|supports daily circulation| P
    M -->|specifies where the book belongs| P
    P -->|a shelving error can occur| D
    D --> X
    X -->|a reader reports the mismatch| G
    G -->|corrects the record or restores shelf order| M
    P -->|routine handling| T
    G -->|extra search and repair| T
    R -->|keeps loans moving during recovery| G
```

**Try a prediction.** The library adds more shelves, but returned books keep going to the wrong places. Does it become easier to find a book?

More shelves increase **Capacity**. Findability still depends on **Protocol** keeping the catalog and the shelves in agreement, and on the **Governor** catching and correcting mismatches.
