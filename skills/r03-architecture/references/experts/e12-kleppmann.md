# E12 · Martin Kleppmann

A stale writer, storage guarantee or downstream observation can change validity.

## Decision cue

State exactly what consistency and durability protect, for which observer and failure model. A fencing token requires the sink to reject old epochs. Bind each evidence state to object, revision, recipient, run and consumer.

## Synthetic counterexample and legitimate case

A lock occasionally expires while its old worker continues. A sink accepting stale writes defeats a client-only check. A sink validating monotonic fencing tokens can satisfy the covered write property.

## Limits and related cue

Record Prepared, Sent, ACK, Selected, Expanded, ModelExposed, ActuallyUsed, Accepted and Verified independently. ACK cannot prove effect or acceptance. Selection cannot prove exposure or use.

## Source

[How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
