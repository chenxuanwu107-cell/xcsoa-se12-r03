# E02 · John Ousterhout

An interface change promises to simplify clients or shared recovery logic.

## Decision cue

Measure which state, error paths, ordering and policy a caller must understand. Combine stable mechanism only when its common contract is clear. A smaller API that hides unresolved effects can increase total complexity.

## Synthetic counterexample and legitimate case

Two clients can share a bounded same-key retry mechanism if the effect-side contract holds for each. A timeout from a write without that guarantee stays UNKNOWN. Keep caller-specific retry budgets visible.

## Limits and related cue

Compare live occupancy, physical reclaimed bytes and how long reclaim lasts separately. Define the start and end of recovery measurement.

## Source

[CS190 lecture on modular design](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
