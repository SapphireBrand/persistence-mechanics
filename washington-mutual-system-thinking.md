# System Thinking · How Washington Mutual ran out of room to operate

A bank run is a business version of the water tank. Withdrawals are the draw. Cash, assets that can quickly be sold, and available borrowing determine how much of that draw the bank can meet.

**What had to persist?** Washington Mutual Bank’s ability to honor withdrawals and other payments as they came due while continuing to operate as a bank.

**Brief history.** Mortgage losses and an earlier wave of withdrawals had already put WaMu under pressure. After Lehman Brothers failed on September 15, 2008, WaMu lost **$16.7 billion in deposits over eight business days**. It could no longer raise cash fast enough to meet expected withdrawals and other obligations. Regulators closed the bank on September 25, and JPMorgan Chase took over its banking operations. The bank failed while customer accounts continued under a new operator. [Treasury and FDIC oversight review](https://oig.treasury.gov/system/files/Documents/10-002EV.pdf) · [FDIC account of the transfer](https://www.fdic.gov/resources/resolutions/bank-failures/failed-bank-list/wamu.html)

```mermaid
flowchart TD
    D["Disturbance · Withdrawals surge"]
    P["PROTOCOL · Withdrawal and settlement procedures<br/>Turn customer requests into payments."]
    C["CAPACITY · Cash, saleable assets, and available borrowing<br/>Supply the funds needed to make payments."]
    M["MAP · Account ledgers and liquidity forecasts<br/>Show what the bank owes and what it can pay."]
    G["GOVERNOR · Treasury and risk management<br/>Decide when to raise cash and which funding sources to use."]
    T["TOLL · Cost of making and funding payments<br/>Processing takes staff and systems.<br/>Replacement borrowing incurs interest."]
    R["MARGIN · Liquidity buffer above expected needs<br/>Absorbs withdrawals beyond the normal forecast."]
    F["Failure threshold<br/>Available funds fall short of payments due."]

    D --> P
    P -->|payments draw down cash| C
    P -->|updates balances| M
    C -->|available funds| M
    M -->|shows a widening cash shortfall| G
    G -->|tries to replenish cash| C
    G -->|raising funds incurs costs| T
    P -->|processing incurs costs| T
    C -->|headroom shrinks as withdrawals continue| R
    R -->|buffer exhausted and funding falls short| F
```

**Try a prediction.** Two banks own the same dollar value of assets. One can turn much more of its assets into cash today. Which can withstand a bigger run? The second bank has greater **Capacity** to make immediate payments. Its **Margin** is the part of that capacity left over after expected payments are covered.
