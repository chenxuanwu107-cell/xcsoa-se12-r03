# Conditional architecture method

Choose modules by decision. R03 has five responsibilities: make the outcome sufficient for its intended use, find the least burdensome compatible change, establish authority over facts, reason about effects, and keep recovery/evolution viable.

## UM01 — Purpose, obligations and next action
Bind the actual consumer, effective contract and use. Recover obligations from the original request and current consumer observations. Classify unknowns by whether they affect legality, candidate ranking, verification, implementation freedom or future scope. A missing permission fact limits the affected action. A ranking unknown can still support a conditional comparison. A valid empty result can be success. An uncertain effect remains UNKNOWN. Use REVIEWABLE for a claim the reader can challenge, HANDOFF_READY for enough information to proceed without inventing obligations, and VERIFIED_WITH_SCOPE for actual independently checked results within a named scope.

## UM02 — Authority and derived state
For each canonical fact name the logical writer, valid mutation routes, consumers, conflict resolver, version and recovery source. Distinguish canonical state, projections, caches, observations, proposals and run records. Multiple copies, replication or sharding can implement one logical authority. During staged migration specify authoritative write path, replication direction and fencing per stage. A derived queue declaring independent success from UNKNOWN is a second authority if it can drive effects.

## UM03 — Behavior contract and implementation freedom
Compare what real consumers observe across success, empty results, errors, UNKNOWN, cancellation, retry, ordering, concurrency, resource bounds, lifecycle and revocation. Identify whether the change is a contract revision, bug repair or equivalent refactor. Keep promised behavior while allowing alternative implementations. Bind representation invariant, abstraction function, observers and history constraints when substitution matters. Equal signatures can conceal a change from version-specific completeness to an arbitrary count.

## UM04 — Read, dispatch, commit and revoke
Bind subject, scope, authority and real enforcement points. R is effective revocation, D dispatch, E the specified effect commit. In D < R < E, prove the relevant effect point prevents a revoked operation under the contract. Checking at read or dispatch leaves a possible gap. A late observation can support reconciliation without renewing authority. Permit normal completion under applicable current permission. A resource must enforce a fence for it to protect the resource.

## UM05 — Time, concurrency and primitive scope
List decision reads, writes, commit boundary, time sources and exact primitive/configuration. Check meaningful interleavings including a changed read dependency outside the write set. Distinguish event, observed, authorization, effective and commit time. Specify atomicity, isolation, linearizability, durability and progress independently. Atomic individual reads/writes do not make a compound update atomic. Local transaction/outbox commit cannot by itself prove exactly-once external effects. Deduplication and fencing solve different obligations. Prefer a short sufficient argument when the domain is closed.

## UM06 — Recovering an UNKNOWN effect
Bind the logical operation, target, intended semantic payload, prior attempts, provider contract/scope/key, current permission, deadline and cumulative budget. Distinguish timeout, local cancellation, unknown effect, terminal no-effect and reconciliation. Evaluate two independent safety routes.

- **Effect-side atomic deduplication.** Within the valid retention window and exact scope, the same key and semantic payload are jointly enforced by the effecting system with its mutation. Cover concurrent, repeated and late arrivals. A bounded same-key retry can be safe while a prior request is still in flight.
- **Terminal no-effect.** Trustworthy evidence rules out effects from every old attempt, including late effects. Proceed only under the recovery contract. This route can work without provider deduplication. Timeout, instantaneous absence, local cancellation and TTL expiry are insufficient alone.
- If terminal no-effect is established, the old key is closed and same-key reuse cannot restart the operation, a narrower contract may allow a unique bounded replacement key. Require effective writer authority, concurrency-safe replacement, recorded key generations, the same logical identity/intent/payload and unchanged cumulative budget/deadline. Honor narrower effective rules such as reconcile-only or no-new-key coordination contracts.

Evaluate cancellation/cleanup, revocation, rollback, compensation, retraction and reconciliation individually. Apply a local HOLD to the unsupported effect and continue safe observation where authorized. Adequate evidence for either route plus current authority can allow recovery.

## UM07 — Quality scenarios and comparable evidence
State stimulus source, stimulus, environment, affected object, expected response and measure. Keep hard constraints before trade-off ranking. Compare versions, workload, units, denominator, window, boundaries and aggregation. A mean of per-host percentiles generally differs from a pooled percentile. Include shared causes and failover load in reliability. Distinguish a risk, a response-sensitive parameter and a trade-off across qualities. Leave unmeasured values UNKNOWN. A small scenario review carries its own scope.

## UM08 — Compare smallest lawful changes with full obligations
Consider no architecture change, repair in the current owner, interface extension, thin adaptation and bounded new component where plausible. Compare engineering, runtime, testing, migration, recovery, maintenance, coordination, comprehension and removal burden. Explicitly distinguish historical alternatives from new proposals. A bounded addition can enter comparison when smaller routes cannot meet necessary obligations **or** when a lawful incumbent has credibly greater lifecycle burden at equal obligations. Apply actual adoption and resource gates separately. Preserve a sufficient lighter incumbent. Keep essential isolation even if it adds a boundary. Claim a decision within the alternatives considered.

## UM09 — Views and decision records
Choose the minimum view that answers a consumer's question. Use sequence for timing, ownership for mutation, or deployment for failure domains where useful. Bind object/version, assumptions, alternatives, consequences, dissent, author, reviewer, owner and reopen trigger. Proposal, merge, release, deployment and approval each need their own evidence. Preserve omitted information that would limit the decision.

## UM10 — Evolution, persistence and recovery
For each migration stage give entry, writer, replication direction, supported old readers/writers, failure behavior and irreversible finalization. Compare binary rollback, metadata/data restoration, external compensation and business reconciliation separately. Verify persistence contracts for the exact runtime and storage setup. A backup needs restoration evidence before it supports a tested recovery claim. Permit reversible-stage rollback when the contract supports it. Define useful post-change feedback and follow-up triggers from the real consumer.

## UM11 — Independent oracles and evidence
Bind the tested revision, environment, actual path, timing window, pass/fail/inconclusive criteria, legitimate positive controls and a counterexample. Distinguish design, implementation observed, unit/integration run, binding provider/runtime, production evidence and human acceptance. Preserve failed attempts and missing exposure or attribution. A passing wrapper or prepared test alone is insufficient. Correct cleanup with a valid later result can support its specific path. An independent oracle can prove a property in a complete finite domain within that scope.

## UM12 — Benefit, applicability and stop
Bind any benefit claim to a complete, real baseline and measured analysis, implementation, recovery and maintenance costs. Future comparison should include false allowance and false refusal. Research hypotheses, actual behavior, independent verification, adoption and production authority have distinct evidence. Stop on a sufficient decision or clearly bounded blocker. Reopen only affected claims on new constraints, writers, consumers, lawful alternatives or counterevidence.

## Human co-design and exploration
For a vague vision, use contrasting sketches, examples or short questions to develop the problem together. For a clear but consequential fork, offer a thesis with assumptions, plausible alternative, falsifier and cost sensitivity before inviting the human to shape the choice. Preserve authority over requirements and budgets while challenging estimates and technical assumptions. Treat end-to-end user and maintenance friction as a heuristic. Distinguish a newly discovered system relationship from a new mechanism. Generation may start from a need and seek mechanisms, or from a sourced mechanism and propose an opportunity hypothesis. In either direction test the correspondence, prior art, failure condition and conventional alternative. Claim user demand or novelty only with evidence. An already authorized bounded PoC records purpose, scope, time/cost, data/tool rights, reversal, stop and reviewer. Unmet preconditions can be surfaced without expanding the task.
