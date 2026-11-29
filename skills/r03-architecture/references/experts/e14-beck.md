# E14 · Kent Beck

A green run or an intermediate cleanup would justify a decision.

## Decision cue

Name what would fail if the unwanted behavior existed and control all inputs affecting that distinction. Identify actual executed test, outcome and scope separately from wrapper status. Keep short feedback tied to a real hypothesis.

## Synthetic counterexample and legitimate case

A regression case can accidentally miss asynchronous cleanup when teardown races with its assertion. An explicit completion signal can make the check informative. A failure at commit can warrant resetting even when the test body passed.

## Limits and related cue

An isolated subset or a direct generalization can be legitimate when supported by the case. Tidy first only when the upcoming change benefits enough.

## Source

[Test Driven Development by Example — publisher catalog](https://www.informit.com/store/test-driven-development-by-example-9780321146533)

The linked work anchors this lens. The application, synthetic examples and decision limits express R03's research adaptation. Other local evidence is required to establish applicability.
