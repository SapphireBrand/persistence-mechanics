# System Thinking · How a choir stays together

**What persists?** The singers maintain a shared tempo and place in the score, even as individual singers breathe, miss notes, or enter early.

```mermaid
flowchart TD
    D["Disturbance<br/>The altos enter one beat early."]
    C["CAPACITY · Singers and their voices<br/>Each section has singers who can carry its part."]
    M["MAP · Score and shared count<br/>Singers use the score and count the beats<br/>to track where they are in the piece."]
    G["GOVERNOR · Conducting and self-correction<br/>The conductor holds the beat.<br/>The altos stop and wait for the intended entrance."]
    P["PROTOCOL · Cues and listening<br/>Singers watch the conductor’s gestures<br/>and listen to the other sections."]
    T["TOLL · Effort and time to correct<br/>Singers spend attention tracking the cue,<br/>adjusting their breathing, and re-entering."]
    R["MARGIN · Room to recover<br/>Other sections hold their parts, and the next<br/>clear cue gives the altos a place to rejoin."]

    D -->|creates a mismatch between sections| P
    C -->|provides audible reference points| P
    P -->|helps singers locate the current beat| M
    M -->|identifies the intended entrance| G
    G -->|signals the entrance through gestures| P
    P -->|brings the altos back in sync| C
    G -->|correction takes effort| T
    R -->|gives the choir time to recover| G
```

**Try a prediction.** The altos enter early again, but this time the other sections follow them. What changes?

The choir loses an audible reference for the intended beat. A clear conducting cue may still bring everyone back together, but the **Margin** for recovery has shrunk. The same mistake can be recoverable or disruptive depending on how the rest of the choir responds.
