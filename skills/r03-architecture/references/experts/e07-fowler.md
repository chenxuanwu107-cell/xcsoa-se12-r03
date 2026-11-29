# E07 · Martin Fowler

A change mixes structural cleanup with behavior or migration.

## Decision cue

Name current behavior, future behavior and exact dependency boundary. Use small preserving steps to keep review and rollback intelligible. Separate a zero-new-edge boundary from a time-bounded, explicitly allowed increase with a removal owner and trigger.

## Synthetic counterexample and legitimate case

Moving internal parsing under an equivalent contract is a refactor. Returning a different partial result is a behavior change. A temporary migration dependency can be valid when the applicable stage permits it and tests its removal.

## Limits and related cue

Tie fitness evidence to the actual constraint. A CI check can enforce a dependency rule, while a successful CI job alone says little about migration behavior.

## Source

[Refactoring, second edition — author guide](https://martinfowler.com/articles/refactoring-2nd-ed.html)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
