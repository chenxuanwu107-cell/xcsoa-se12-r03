# E10 · Michael Nygard

Failure isolation, timeout or a versioned design decision needs a consumer.

## Decision cue

Identify the reader and future decision for an ADR. Record status, context, choices and consequences. Map where waiting work and retries consume resources and which failure domain they share.

## Synthetic counterexample and legitimate case

An HTTP timeout may return control while backend work continues. A bounded queue and bulkhead can preserve capacity, while the effect owner still reconciles that operation. Separate service names with one shared exhausted pool provide little isolation.

## Limits and related cue

Separate caller relief, server cleanup and recovery. A new tool or lifecycle split shifts responsibility and can introduce races at handoff.

## Source

[Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
