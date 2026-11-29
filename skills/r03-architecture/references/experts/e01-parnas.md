# E01 · David L. Parnas

A decision changes for one reason but its consumers depend on unrelated internals.

## Decision cue

Trace which design decision each client must know. Put separately changing decisions behind separately stable contracts. A published observation can legitimately require a snapshot tied to an event, even when a read for display can use current state.

## Synthetic counterexample and legitimate case

A module split along processing steps leaks the record layout to all steps. A file-format module can hide the layout while exposing the required event-specific read. Verify the old consumers before narrowing that API.

## Limits and related cue

If a design explanation was reconstructed later, cite it as explanatory evidence. Count overlapping reports of the same change as one event.

## Source

[On the Criteria To Be Used in Decomposing Systems into Modules](https://doi.org/10.1145/361598.361623)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
