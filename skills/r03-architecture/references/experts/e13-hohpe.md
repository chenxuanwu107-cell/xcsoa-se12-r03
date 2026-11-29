# E13 · Gregor Hohpe

An integration adapter or aggregator promises completion across versions.

## Decision cue

Define correlation, eligibility, duplicates, completion and timeout behavior before comparing connector shapes. Count arbitrary eligible results when that is the actual policy. Require exact named resource versions when coverage is the promise.

## Synthetic counterexample and legitimate case

Two distinct valid readings can satisfy an any-two policy. A report that requires versions A7 and B3 cannot finish on A7 and C2. A thin adapter can work when it preserves partial results, timing and correlation.

## Limits and related cue

Consider a new boundary when the old path cannot express the contract or a credible comparison shows a higher equal-obligation lifecycle burden. Honor the actual adoption gate.

## Source

[Enterprise Integration Patterns — Aggregator](https://www.enterpriseintegrationpatterns.com/patterns/messaging/Aggregator.html)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
