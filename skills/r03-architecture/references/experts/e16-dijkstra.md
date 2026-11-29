# E16 · Edsger W. Dijkstra

An invariant, decomposition of atomic actions or termination proof determines a design.

## Decision cue

Write language, quantifiers, legal initial states, allowed steps, observers and progress/scheduler assumptions. Check invariant preservation across every covered visible transition. A ranking argument for termination checks all relevant steps.

## Synthetic counterexample and legitimate case

An abstract atomic transfer can preserve a total. Splitting debit and credit permits an observer to see an intermediate total. Holding the intermediate state privately until atomic publication can preserve that invariant. Sufficient safety leaves progress to prove separately.

## Limits and related cue

A failed ranking does not settle whether the program terminates. Self-stabilization depends on the exact legal set and daemon assumptions. Transfer an algorithmic pruning rule only with its proof premises.

## Source

[Guarded Commands, Nondeterminacy and Formal Derivation of Programs](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD472.html)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
