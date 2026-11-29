# E06 · Barbara Liskov

Replacing a type, interface or adapter could change client-visible histories.

## Decision cue

Check representation invariant and abstraction function for each implementation. Compare legal calls, outcomes, exceptions and all relevant histories and observers, including aliasing. A state-based refinement or an appropriate behavioral/history argument must cover the full contract.

## Synthetic counterexample and legitimate case

An alternate collection representation can be valid despite different storage. A mutable substitute with a visible removal operation can break a promised history even when the inherited method signatures match.

## Limits and related cue

A hidden internal strategy may differ. Use a contract-level counterexample tied to a real observer before forcing implementation sameness.

## Source

[A Behavioral Notion of Subtyping (with Jeannette Wing)](https://www.cs.cmu.edu/~wing/publications/LiskovWing94.pdf)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
