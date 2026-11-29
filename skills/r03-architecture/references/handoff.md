# R01, R02 and standalone handoff

R01 input can be a bounded requirements note. Preserve original request/span, exact artifact and revision, audience/use, obligations and exceptions, acceptance intent, factual assumptions, conflicts, unknowns and evidence. If the proposed architecture changes that intent, show precisely what changes and send the decision to the requirements owner.

For R02, a short architecture decision should identify producer, actual consumer, use and phase, exact object/version/representation and evidence, effective constraints and authorization, dependencies and shared resource effects, chosen route and alternatives, relevant omitted evidence, next action, owner and stop/reopen trigger. Design may challenge incorrect resource assumptions. Actual coordination and dispatch remain with the existing owner.

Standalone use can send the same record directly to the consumer and use the actual requirements and resource authorities. Use a short paragraph when enough. State REVIEWABLE, HANDOFF_READY or VERIFIED_WITH_SCOPE only for the purpose supported. State execution NOT_RUN when no run occurred. Acknowledgment, testing, consumption, acceptance and independent verification require their respective evidence. Keep protected evidence with its authorized custodian and state what an omitted source prevents the recipient from concluding.

For UNKNOWN recovery, include original logical operation, pending attempts, effect-owner contract and evidence route, authority/budget and any narrower accepted no-new-key or reconcile-only obligation. Resolve an apparent conflict with the actual effective contract before changing key or retry behavior.
