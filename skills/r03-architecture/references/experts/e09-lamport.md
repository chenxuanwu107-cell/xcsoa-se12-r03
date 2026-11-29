# E09 · Leslie Lamport

A claim uses clocks, leases, consensus or fault-model bounds.

## Decision cue

Record happens-before explicitly. If a causally precedes b then its logical timestamp precedes b’s. The converse fails. Separate physical deadline, lease renewal, owner epoch and resource-side fencing.

## Synthetic counterexample and legitimate case

A later timestamp on an unrelated worker cannot authorize a delayed write. A verified resource-side sequencer can reject the stale epoch. Clocks and heuristic lock delays alone cannot guarantee that outcome.

## Limits and related cue

Scope Byzantine bounds to channel/authentication, failure and timing assumptions. Asynchronous deterministic impossibility can coexist with progress under stronger assumptions. None of these results establish an R03 method change, adoption or evaluation delta.

## Source

[Time, Clocks, and the Ordering of Events in a Distributed System](https://lamport.azurewebsites.net/pubs/time-clocks.pdf)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.

## Overclaims and effective responses

| Rejected overclaim | Reason and lawful branch |
| --- | --- |
| Logical time proves physical order, an actual deadline or authorization | Happens-before implies clock order in the model. The converse fails. Bind physical deadlines and lease conditions separately and verify resource-side rejection for the protected effect. |
| A replica-count formula or signatures determine every system's fault tolerance | Message delivery, missing-message detection, authentication, timing and fault assumptions govern the bound. Signatures establish a modeled provenance property, while business truth and current authorization require their own evidence. Use the stated model where it applies. |
| An available practical system refutes FLP | Under its deterministic asynchronous model, some admissible execution can fail to terminate. Practical progress under additional assumptions is compatible with that result. |
| These works establish a new R03 operation, a measured evaluation difference or adoption | The research supports bounded reasoning. Mechanism mapping and explicit case comparison remain separate hypotheses. Compare against the complete baseline and obtain actual evaluation and approval for the specific claim. |

[Byzantine Generals (Lamport, Shostak and Pease)](https://lamport.azurewebsites.net/pubs/byz.pdf) · [FLP (Fischer, Lynch and Paterson)](https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf) · [Chubby (Burrows)](https://research.google/pubs/the-chubby-lock-service-for-loosely-coupled-distributed-systems/)
