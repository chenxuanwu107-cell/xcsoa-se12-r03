# E11 · Pat Helland

A business operation spans independent entities or an unreliable message boundary.

## Decision cue

Name entity/transaction boundary, message identity and effect owner. Record intent locally and reconcile remote outcomes. Ask which receiver-side mutation can atomically include deduplication and which effects need separate contracts.

## Synthetic counterexample and legitimate case

Persisting shipment intent with a local outbox preserves the local commitment. Retried delivery can still duplicate an effect unless its destination handles that case. A proven terminal no-effect path can support a lawful retry with its own prerequisites.

## Limits and related cue

Compensation is a separately authorized effect. Preserve original history and correlate both effects to the durable operation identity.

## Source

[Life beyond Distributed Transactions: An Apostate’s Opinion](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
